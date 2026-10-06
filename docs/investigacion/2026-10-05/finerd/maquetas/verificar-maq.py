import sys,hashlib,json,os
from playwright.sync_api import sync_playwright
SCR=os.path.dirname(os.path.abspath(__file__))
CHROME=os.environ.get('CHROME','/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
JS_TOKENS="""()=>{const out={};function walk(rules){for(const r of rules){if(r.cssRules&&r.cssRules.length){walk(r.cssRules)}if(r.style){for(const p of r.style){if(p.startsWith('--')){const sel=(r.selectorText||'')+(r.parentRule&&r.parentRule.conditionText?' @'+r.parentRule.conditionText:'');out[sel+'|'+p]=r.style.getPropertyValue(p).trim()}}}}}for(const ss of document.styleSheets){try{walk(ss.cssRules)}catch(e){}}return out}"""
JS_I18N="""()=>{const a=Object.keys(I18N.es),b=Object.keys(I18N.en);return {es:a.length,en:b.length,soloEs:a.filter(k=>!(k in I18N.en)),soloEn:b.filter(k=>!(k in I18N.es))}}"""
def webp_md5(path):
    ls=[l for l in open(path,encoding='utf-8').read().split('\n') if l.startswith('const WEBP=')]
    return (len(ls), hashlib.md5(ls[0].encode()).hexdigest() if ls else None)
def leer(path):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CHROME)
        pg=b.new_page(viewport={'width':390,'height':844})
        pg.goto('file://'+path)
        tok=pg.evaluate(JS_TOKENS); i18n=pg.evaluate(JS_I18N)
        b.close()
    return tok,i18n
base=SCR+'/copia/app/index.html'
btok,bi18n=leer(base); bw=webp_md5(base); bsw=open(SCR+'/copia/app/sw.js','rb').read()
print('base: tokens',len(btok),'I18N',bi18n['es'],bi18n['en'],'WEBP lineas',bw[0])
for m in sys.argv[1:] or ['E1','E2','E3']:
    path=f'{SCR}/maq-{m}/app/index.html'
    s=open(path,encoding='utf-8').read()
    tok,i18n=leer(path); w=webp_md5(path)
    cambiados={k:(btok[k],tok.get(k)) for k in btok if tok.get(k)!=btok[k]}
    nuevos=[k for k in tok if k not in btok]
    r={'maqueta':m,'WEBP_igual':w==bw,'tokens_cambiados_o_quitados':cambiados,'tokens_nuevos':nuevos,
       'I18N':i18n,'lookbehind':'(?<' in s,'sw_igual':open(f'{SCR}/maq-{m}/app/sw.js','rb').read()==bsw,
       'otros_archivos_igual':all(open(f'{SCR}/maq-{m}/app/{f}','rb').read()==open(f'{SCR}/copia/app/{f}','rb').read() for f in os.listdir(SCR+'/copia/app') if f not in('index.html','sw.js') and os.path.isfile(SCR+'/copia/app/'+f))}
    print(json.dumps(r,ensure_ascii=False))
