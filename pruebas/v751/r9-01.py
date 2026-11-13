import os as _os
APP=_os.environ.get('APP') or _os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R9-01: con la app en segundo plano nunca llegaba la versión nueva (docs/investigacion/2026-09-30/revision-codigo/R9.md).
# Levanta un servidor local con una copia de app/, publica otra versión (título «Homecoming V2» y caché subido) y simula volver a la app.
# c1 · al volver, la versión nueva se aplica sola. c2 · con una hoja abierta y texto escrito no recarga; al cerrarla sí.
# c3 · con Armá tu plan a medias no recarga; al terminar sí. c4 · la primera instalación no recarga la página.
# c1–c3 fallan con v7.50. Usa assert, reloj fijo, imprime JSON. APP puede ser la carpeta app o su index.html; SOLO=c1 corre uno.
import asyncio,json,shutil,tempfile,threading,random,re,hashlib,http.server
from playwright.async_api import async_playwright
SOLO=_os.environ.get('SOLO')
if APP.startswith('file://'):APP=APP[7:]
if APP.endswith('.html'):APP=_os.path.dirname(APP)

SITE=tempfile.mkdtemp(prefix='r901-'); shutil.copytree(APP,SITE,dirs_exist_ok=True,ignore=shutil.ignore_patterns('stk-*'))  # v7.98 (spec 6av = 6p): sin los stickers de 960, pero con stk/barrio-*, que pide la bienvenida (sin ellos, 404 en la consola)
LOG=[]
class H(http.server.SimpleHTTPRequestHandler):
  def __init__(s,*a,**k):super().__init__(*a,directory=SITE,**k)
  def log_message(s,*a):pass
  def do_GET(s):
    # Como Netlify: ETag por contenido y max-age=0. Sin esto el 304 por Last-Modified (segundos enteros) devuelve el HTML viejo si se publica en el mismo segundo.
    p=s.path.split('?')[0]; LOG.append((p,s.headers.get('Sec-Fetch-Mode',''))); del s.headers['If-Modified-Since']
    f=s.translate_path(p); f=_os.path.join(f,'index.html') if _os.path.isdir(f) else f; s.etag=None
    if _os.path.isfile(f):
      s.etag='"'+hashlib.md5(open(f,'rb').read()).hexdigest()+'"'
      if s.headers.get('If-None-Match')==s.etag:s.send_response(304);s.end_headers();return
    super().do_GET()
  def end_headers(s):
    s.send_header('Cache-Control','public, max-age=0, must-revalidate')
    if getattr(s,'etag',None):s.send_header('ETag',s.etag)
    super().end_headers()
PORT=random.randint(20000,59999); SRV=http.server.ThreadingHTTPServer(('127.0.0.1',PORT),H)
threading.Thread(target=SRV.serve_forever,daemon=True).start(); B=f'http://127.0.0.1:{PORT}/'
def navs():return sum(1 for p,m in LOG if p=='/' and m=='navigate') # navegaciones de la página (la instalación del SW también pide «/», pero sin modo navigate)
VER=[0]
def publicar():
  """Sube la versión: título «Homecoming V{n}» y caché del sw.js distinto."""
  VER[0]+=1; n=VER[0]; p=_os.path.join(SITE,'index.html'); s=open(p,encoding='utf-8').read()
  s=re.sub(r'<title>Homecoming[^<]*</title>',f'<title>Homecoming V{n}</title>',s,1); open(p,'w',encoding='utf-8').write(s)
  w=_os.path.join(SITE,'sw.js'); t=open(w,encoding='utf-8').read(); t=re.sub(r"homecoming-v[0-9][0-9a-z.-]*",f"homecoming-v7.900{n}",t,1); open(w,'w',encoding='utf-8').write(t)
  return f'Homecoming V{n}'

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def nueva(clock='2026-09-30T10:00:00-06:00'):
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
      await pg.clock.install(time=clock)
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(B); await pg.wait_for_function("navigator.serviceWorker.controller!==null",timeout=15000); await pg.wait_for_timeout(800)
      return ctx,pg,errs
    async def ejemplo(pg):
      await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    async def volver(pg):
      """Simula irse al fondo y volver: visibilitychange oculto → visible, como en R9.md."""
      for st in ('hidden','visible'):
        await pg.evaluate(f"Object.defineProperty(document,'visibilityState',{{value:'{st}',configurable:true}});document.dispatchEvent(new Event('visibilitychange'))")
        await pg.wait_for_timeout(300)
      await pg.evaluate("delete document.visibilityState")
    async def titulo_en(pg,esp,ms):
      # se consulta a mano: una recarga a medias tumba wait_for_function
      for _ in range(ms//250):
        try:
          if await pg.title()==esp:await pg.wait_for_load_state();return True
        except Exception:pass
        await pg.wait_for_timeout(250)
      return False
    def quiero(k):return not SOLO or SOLO==k
    allerr=[]

    # c1 · al volver a la app llega la versión nueva y los datos siguen
    if quiero('c1'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      antes=await pg.evaluate("({t:document.title,n:S.debts.length,name:S.debts[0].name})")
      esp=publicar(); del LOG[:]; await volver(pg)
      llego=await titulo_en(pg,esp,10000); await pg.wait_for_load_state(); await pg.wait_for_timeout(3000)
      despues=await pg.evaluate("({t:document.title,n:S.debts.length,name:S.debts[0].name,pend:typeof swPend==='undefined'?null:swPend})")
      R['c1']={'antes':antes['t'],'esperado':esp,'despues':despues,'pidio_sw':any(p=='/sw.js' for p,m in LOG),'llego':llego,'navegaciones':navs()}
      assert llego and despues['t']==esp and R['c1']['navegaciones']==1,R['c1']
      assert despues['n']==antes['n'] and despues['name']==antes['name'],R['c1']
      assert R['c1']['pidio_sw'],R['c1']
      allerr+=errs; await ctx.close()

    # c2 · con una hoja abierta y algo escrito no recarga; al cerrar la hoja sí, sin perder lo guardado
    if quiero('c2'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      viejo=await pg.title()
      await pg.evaluate("shSettings('sName')"); await pg.wait_for_timeout(300); await pg.fill('#sName','Prueba R9')   # 16a (6l Q): la hoja chica del nombre
      esp=publicar(); await volver(pg); await pg.wait_for_timeout(6000)
      con_hoja=await pg.evaluate("({t:document.title,hoja:sheetOpen(),val:document.getElementById('sName').value,pend:typeof swPend!=='undefined'&&swPend})")
      R['c2_con_hoja']=con_hoja
      assert con_hoja['t']==viejo and con_hoja['hoja'] and con_hoja['val']=='Prueba R9' and con_hoja['pend'] is True,R['c2_con_hoja']
      await pg.click('[data-action=set-save]'); await pg.wait_for_timeout(300); await pg.evaluate("closeSheet(true)")   # 16a: «Guardar» vuelve a Ajustes; se cierra para que llegue la versión nueva
      llego=await titulo_en(pg,esp,10000)
      R['c2_al_cerrar']={'llego':llego,'t':await pg.title(),'nombre':await pg.evaluate("S.name")}
      assert llego and R['c2_al_cerrar']['nombre']=='Prueba R9',R['c2_al_cerrar']
      allerr+=errs; await ctx.close()

    # c3 · con Armá tu plan a medias no recarga; al salir del armado sí
    if quiero('c3'):
      ctx,pg,errs=await nueva(); await ejemplo(pg)
      viejo=await pg.title()
      await pg.evaluate("wizOpen()"); await pg.wait_for_timeout(250); await pg.click('[data-action=wiz-next]'); await pg.wait_for_timeout(250); await pg.fill('#wName','Tarjeta nueva')
      esp=publicar(); await volver(pg); await pg.wait_for_timeout(6000)
      en_wiz=await pg.evaluate("({t:document.title,wiz:!!wiz,step:wiz&&wiz.step,val:document.getElementById('wName').value,pend:typeof swPend!=='undefined'&&swPend})")
      R['c3_en_wiz']=en_wiz
      assert en_wiz['t']==viejo and en_wiz['wiz'] and en_wiz['step']==1 and en_wiz['val']=='Tarjeta nueva' and en_wiz['pend'] is True,R['c3_en_wiz']
      await pg.evaluate("document.activeElement.blur();wiz=null;render()")
      llego=await titulo_en(pg,esp,10000)
      R['c3_al_salir']={'llego':llego,'t':await pg.title()}
      assert llego,R['c3_al_salir']
      allerr+=errs; await ctx.close()

    # c4 · control: la primera instalación del SW no recarga la página (una sola navegación)
    if quiero('c4'):
      del LOG[:]; ctx,pg,errs=await nueva(); await pg.wait_for_timeout(3000)
      R['c4']={'navegaciones':navs(),'pend':await pg.evaluate("typeof swPend!=='undefined'&&swPend")}
      assert R['c4']['navegaciones']==1 and R['c4']['pend'] is False,R['c4']
      allerr+=errs; await ctx.close()

    R['errores_consola']=allerr
    assert not allerr,allerr
    await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
try:asyncio.run(main())
finally:SRV.shutdown();shutil.rmtree(SITE,ignore_errors=True)
