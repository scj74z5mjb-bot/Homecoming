import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.17 · stickers de Astra (spec 6i): el script revisa e integra; stickerFR usa la imagen si existe y el de código si no.
import asyncio,json,shutil,subprocess,sys,tempfile
from PIL import Image,ImageDraw
from playwright.async_api import async_playwright
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
# v7.51 · reloj fijo: con el reloj del día, del 1 al 4 de cada mes el primer pago también ganaba «Madrugador» (s_early,
# pagaste antes del 5) y drop_ok fallaba con cualquier versión de la app.
RELOJ='2026-09-30T10:00:00-06:00'
RAIZ=_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..'))
SCRIPT=_os.path.join(RAIZ,'herramientas','integrar_stickers.py')
sys.path.insert(0,_os.path.dirname(SCRIPT)); from integrar_stickers import ORDEN

def falso(ruta,size=1024,bg=(0,0,0,0),box=(100,100,924,924),mode='RGBA'):
  im=Image.new('RGBA',(size,size),bg); d=ImageDraw.Draw(im)
  d.ellipse(box,fill=(246,241,231,255)); d.ellipse((box[0]+30,box[1]+30,box[2]-30,box[3]-30),fill=(48,77,181,255))
  (im.convert(mode) if mode!='RGBA' else im).save(ruta)

def correr(*a):
  r=subprocess.run([sys.executable,SCRIPT,*a],capture_output=True,text=True); return r.returncode,r.stdout

async def main():
  R={}; T=tempfile.mkdtemp()
  # 1) el script: casos malos se rechazan sin escribir nada; los buenos entran sin tocar lo demás
  shutil.copytree(_os.path.join(RAIZ,'app'),_os.path.join(T,'app')); app=_os.path.join(T,'app','index.html')
  # la copia arranca sin stickers de Astra, aunque el repo ya tenga algunos integrados
  L=open(app,encoding='utf-8').read().split('\n'); k=[j for j,l in enumerate(L) if l.startswith('const WEBP=')][0]
  M={a:v for a,v in json.loads(L[k][11:-1]).items() if not a.startswith('stk_')}; L[k]='const WEBP='+json.dumps(M,separators=(',',':'),ensure_ascii=False)+';'
  open(app,'w',encoding='utf-8').write('\n'.join(L)); orig=open(app,'rb').read()
  grandes=_os.path.join(T,'app','stk'); shutil.rmtree(grandes,ignore_errors=True)  # v7.25: la copia arranca sin los de 960
  mal=_os.path.join(T,'mal'); _os.makedirs(mal)
  falso(f'{mal}/stk-01.png'); falso(f'{mal}/stk-02.png',bg=(255,255,255,255)); falso(f'{mal}/stk-03.png',box=(-40,100,900,924))
  falso(f'{mal}/stk-04.png',size=800,box=(80,80,720,720)); falso(f'{mal}/stk-05.png',box=(450,450,600,600)); falso(f'{mal}/stk-06.png',mode='RGB')
  code,out=correr('--carpeta',mal,'--app',app)
  R['bad_rejected']=code==1 and out.count('✗ stk-')==5 and open(app,'rb').read()==orig and not _os.path.exists(grandes)
  ok=_os.path.join(T,'ok'); _os.makedirs(ok)
  for n in (1,2,3,4): falso(f'{ok}/stk-{n:02d}.png')
  code,_=correr('--revisar','--carpeta',ok,'--app',app); R['check_only_writes_nothing']=code==0 and open(app,'rb').read()==orig and not _os.path.exists(grandes)
  code,out=correr('--carpeta',ok,'--app',app); a1=open(app,'rb').read()
  code2,_=correr('--carpeta',ok,'--app',app); R['integrated']=code==0 and code2==0 and 'Integrados 4' in out and open(app,'rb').read()==a1
  lo,ln=orig.decode().split('\n'),a1.decode().split('\n'); i=[k for k,l in enumerate(lo) if l.startswith('const WEBP=')][0]
  mo,mn=json.loads(lo[i][11:-1]),json.loads(ln[i][11:-1])
  R['other_lines_same']=len(lo)==len(ln) and all(x==y for k,(x,y) in enumerate(zip(lo,ln)) if k!=i)
  R['old_art_same']=all(mn[k]==v for k,v in mo.items()); R['new_keys']=[k for k in mn if k not in mo]
  # v7.25 (spec 6e5 A6): el script también escribe la copia de 960 para ver el sticker de cerca
  R['big_written']=sorted(_os.listdir(grandes))==[f'stk-{n:02d}.webp' for n in (1,2,3,4)] and all(Image.open(_os.path.join(grandes,f)).size==(960,960) for f in _os.listdir(grandes))
  # en el repo: cada stk_<id> del mapa tiene su stk-NN.webp de 960 (si falta, tocar el sticker da error de consola) y no sobra ninguno
  L=open(_os.path.join(RAIZ,'app','index.html'),encoding='utf-8').read().split('\n'); mr=json.loads([l for l in L if l.startswith('const WEBP=')][0][11:-1])
  quiero=sorted(f'stk-{ORDEN.index(k[4:])+1:02d}.webp' for k in mr if k.startswith('stk_')); hay=sorted(f for f in _os.listdir(_os.path.join(RAIZ,'app','stk')) if not f.startswith('barrio-')) if _os.path.isdir(_os.path.join(RAIZ,'app','stk')) else []
  R['repo_big_files']=hay; R['repo_big_match']=hay==quiero and all(Image.open(_os.path.join(RAIZ,'app','stk',f)).size==(960,960) for f in hay)
  # v7.98 (spec 6av = 6p): el arte de la bienvenida viva (stk/barrio-*) vive en la misma carpeta y no es un sticker (arriba se excluye de la cuenta);
  # la copia abre en la bienvenida, que lo pide, así que se le pone después de revisar la carpeta (sin él, 404 en la consola)
  for f in _os.listdir(_os.path.join(RAIZ,'app','stk')):
    if f.startswith('barrio-'): shutil.copy(_os.path.join(RAIZ,'app','stk',f),grandes)
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    async def abrir(url,**kw):
      ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR',**kw)
      await ctx.add_init_script('window.__v8Logros = true;')   # K233 (spec 6v8.85 punto 6, capa 99f): esta prueba mide el álbum y la caída de los stickers, que con los logros fuera de la beta no salen
      pg=await ctx.new_page(); await pg.clock.install(time=RELOJ); errs=[]
      pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.clock.set_fixed_time('2026-09-20T10:00:00-06:00')  # reloj fijo: un pago anotado del 1 al 4 del mes gana la sorpresa «s_early» y la caída tenía un sticker de más según el día en que se corría
      await pg.goto(url); await pg.wait_for_timeout(300); return ctx,pg,errs
    # 2) el orden del script es el de ACH
    ctx,pg,errs=await abrir(APP)
    R['order_matches_ACH']=await pg.evaluate("achievements().map(a=>a.id)")==ORDEN
    # 3) en el repo: cada logro ganado usa la imagen si su stk_<id> está integrado, y el de código si no
    await pg.evaluate("S=sample();save();tab='progress';render()"); await pg.wait_for_timeout(300)
    # v7.52 · Progreso B: la tarjeta de los tres usa la misma regla; el álbum completo vive en su hoja
    # v7.82 · spec 6w.8: la tira se cambia por la fila «Tus logros»; la misma regla se mira en las cajitas del álbum
    await pg.evaluate("shAlbum()"); await pg.wait_for_timeout(300)
    R['repo_img_iff_stk_tira']=not await pg.evaluate("!!document.querySelector('.stk-tira')") and await pg.evaluate("[...document.querySelectorAll('#sheet .ach-slot.on')].every(b=>{const e=b.querySelector('.ach-stk');return !!e.querySelector('img')===!!WEBP['stk_'+b.dataset.id]&&!!e.querySelector('svg')===!WEBP['stk_'+b.dataset.id]})&&document.querySelectorAll('#sheet .ach-slot.on').length>0")
    await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
    await pg.evaluate("shAlbum()"); await pg.wait_for_timeout(300)
    R['repo_stk']=await pg.evaluate("Object.keys(WEBP).filter(k=>k.startsWith('stk_'))")
    R['repo_img_iff_stk']=await pg.evaluate("(()=>{const ok=achievements().filter(a=>a.ok),els=[...document.querySelectorAll('#sheet .ach-stk')];return els.length===ok.length&&els.every((e,i)=>!!e.querySelector('img')===!!WEBP['stk_'+ok[i].id]&&!!e.querySelector('svg')===!WEBP['stk_'+ok[i].id]);})()")
    R['errors_repo']=errs; await ctx.close()
    # 4) con 4 stickers integrados: esos 4 son imagen, el resto código; rotación, sombra y caída se conservan
    for tema in ('light','dark'):
      ctx,pg,errs=await abrir('file://'+app,color_scheme=tema)
      await pg.evaluate("S=sample();save();tab='progress';render();shAlbum()"); await pg.wait_for_timeout(400)
      m=await pg.evaluate("""()=>[...document.querySelectorAll('#sheet .ach-stk')].map(e=>{const im=e.querySelector('img'),cs=getComputedStyle(e);
        return {img:!!im,w:im?im.naturalWidth:0,alt:im?im.getAttribute('alt'):null,rot:e.style.getPropertyValue('--r'),tf:cs.transform,sh:cs.filter}})""")
      earned=await pg.evaluate("achievements().filter(a=>a.ok).map(a=>a.id)")
      want=[i in ('plan','ess','pay1','ontime1') for i in earned]
      R[f'{tema}_img_where_expected']=[x['img'] for x in m]==want
      R[f'{tema}_img_288']=all(x['w']==288 and x['alt']=='' for x in m if x['img'])
      R[f'{tema}_rotation_kept']=all(x['rot'] and x['tf']!='none' for x in m)
      R[f'{tema}_shadow_kept']=all('drop-shadow' in x['sh'] for x in m)
      await pg.evaluate("document.querySelector('#sheet .ach').scrollIntoView();document.querySelector('.ach-list').scrollTop=0"); await pg.wait_for_timeout(200)
      await pg.screenshot(path=f's-{tema}.png'); R[f'errors_{tema}']=errs; await ctx.close()
    ctx,pg,errs=await abrir('file://'+app)
    await pg.evaluate("S.onboarded=false;onbStep=6;onbData.debt=3500000;onbData.pay=180000;onbData.sal=950000;render()"); await pg.wait_for_timeout(300)
    await pg.evaluate(V8_ENTRAR); await pg.wait_for_timeout(150); await pg.click('#tourSkip');  # v7.24: el recorrido sale solo al entrar await pg.wait_for_timeout(500)
    await pg.click('.focus-card [data-action=pay]'); await pg.wait_for_timeout(400); await pg.click('[data-action=pay-confirm]'); await pg.wait_for_timeout(900)
    await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(100)
    # v7.52 · el último ganado cae a la vista, en la tarjeta de los tres; los otros del mismo pago caen al abrir el álbum: entre los dos, los mismos tres
    R['drop_tira']=await pg.evaluate("[...document.querySelectorAll('#stkCard .ach-stk.drop')].map(e=>e.querySelector('img')?'img':'svg')")
    await pg.evaluate("shAlbum()"); await pg.wait_for_timeout(100)
    R['drop']=R['drop_tira']+await pg.evaluate("[...document.querySelectorAll('#sheet .ach-stk.drop')].map(e=>e.querySelector('img')?'img':'svg')")
    R['drop_tira_one']=len(R['drop_tira'])==0   # v7.82 · 6w.8: sin tira, los tres caen al abrir el álbum (drop_ok)
    R['drop_ok']=sorted(R['drop'])==['img','img','svg']
    R['errors_drop']=errs; await ctx.close(); await b.close()
  shutil.rmtree(T)
  print(json.dumps(R,ensure_ascii=False,indent=0))
  malos=[k for k,v in R.items() if v is False or (k.startswith('errors') and v)]
  assert R['new_keys']==['stk_plan','stk_ess','stk_pay1','stk_ontime1'] and not malos, malos
asyncio.run(main())
