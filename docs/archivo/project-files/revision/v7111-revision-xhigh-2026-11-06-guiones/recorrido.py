"""Revisión v7.111 · el recorrido de Progreso (6az; 6cb pide revisarlo) y el aviso del logro con el tarrito (6cb.1).
1. En la v7.110 y la v7.111, con pagos: los pasos de TIPS.progress(), qué ilumina cada uno, su texto, y si lo iluminado se ve. Foto del paso 1 (solo para mí).
2. El aviso del logro: primer pago con la interfaz; al cerrar la hoja sale «¡Logro nuevo!…». Mide el tarrito (26 × 36), el alto del aviso,
   que no se salga a 320 px (ES y EN), y cuánto dura (encendido a 3.6 s y apagado a 4.5 s; un aviso normal apagado a 3.0 s).
Uso: python recorrido.py SALIDA.json CARPETA_FOTOS"""
import asyncio, json, sys, os, copy
from playwright.async_api import async_playwright
from base import *
from deshacer import esc_basico

PASOS = r"""()=>{const N=s=>(s||'').replace(/[   ]/g,' ').replace(/\s+/g,' ').trim();const I=I18N[S.lang]||I18N.es;
 return TIPS.progress().map(x=>{const e=document.querySelector(x.sel)||(x.alt?document.querySelector(x.alt):null);const r=e?e.getBoundingClientRect():null;
  return {sel:x.sel,alt:x.alt||null,existe:!!e,alto:r?Math.round(r.height):null,tarrito:e?!!e.querySelector('.jar-r,svg'):null,t:N(I[x.t]),b:N(I[x.b])};});}"""

AVISO = r"""()=>{const e=document.getElementById('toast'),r=e.getBoundingClientRect(),j=e.querySelector('.ach-jar'),jr=j?j.getBoundingClientRect():null,img=j?j.querySelector('img,svg,.jar-r'):null,ir=img?img.getBoundingClientRect():null;
 return {on:e.classList.contains('on'),ach:e.classList.contains('ach'),txt:(e.innerText||'').trim(),toast:[Math.round(r.left),Math.round(r.right),Math.round(r.height)],vw:innerWidth,
  jar:jr?[Math.round(jr.width),Math.round(jr.height)]:null,img:ir?[Math.round(ir.width),Math.round(ir.height),Math.round(ir.top-r.top),Math.round(r.bottom-ir.bottom)]:null};}"""


async def pasos(br, url, ver, fotos):
    ctx, pg, errs = await abrir(br, url)
    await cargar(pg, esc_basico(), '2026-11-06')
    for i in ('dA', 'dB'):
        await pg.evaluate(JS_PAY, [i, None, None, False])
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};save(true);}")
    await pg.wait_for_timeout(300)
    await pg.evaluate("()=>startTour('progress',0)")
    await pg.wait_for_timeout(700)
    L = await pg.evaluate(PASOS)
    await pg.screenshot(path=os.path.join(fotos, f'recorrido-paso1-v{ver}.png'))
    await ctx.close()
    return {'ver': ver, 'pasos': L, 'errores': errs}


async def aviso(br, url, lang, W):
    ctx, pg, errs = await abrir(br, url, lang=lang, W=W)
    st = esc_basico(); st['lang'] = lang
    await cargar(pg, st, '2026-11-06')
    await pg.evaluate("()=>{tab='progress';render(true);}")
    await pg.evaluate(JS_PAY, [ 'dA', None, None, False])   # deja la hoja como la deja «Anotar el pago»
    await pg.evaluate("()=>{try{closeSheet()}catch(e){}}")
    out = {'lang': lang, 'W': W}
    await pg.wait_for_timeout(250)
    out['t0.25'] = await pg.evaluate(AVISO)
    # esperar a que salga el de logro (puede ir después de «Pago registrado»)
    for i in range(40):
        a = await pg.evaluate(AVISO)
        if a['ach'] and a['on']: break
        await pg.wait_for_timeout(100)
    out['logro'] = a
    await pg.wait_for_timeout(3500)
    out['logro+3.5s'] = await pg.evaluate(AVISO)
    await pg.wait_for_timeout(1000)
    out['logro+4.5s'] = await pg.evaluate(AVISO)
    # aviso normal
    await pg.evaluate("()=>toast(t('undo_done'))")
    await pg.wait_for_timeout(2300)
    out['normal+2.3s'] = await pg.evaluate(AVISO)
    await pg.wait_for_timeout(700)
    out['normal+3.0s'] = await pg.evaluate(AVISO)
    # el texto de logro más largo del diccionario, a este ancho
    larg = await pg.evaluate("()=>{const I=I18N[S.lang];let b='';ACH.forEach(a=>{const m=t('ach_new',{name:t('ach_'+a.id)});if(m.length>b.length)b=m;});return b;}")
    await pg.evaluate("(m)=>toast(m,true)", larg)
    await pg.wait_for_timeout(400)
    out['largo'] = await pg.evaluate(AVISO)
    out['errores'] = errs
    await ctx.close()
    return out


async def main():
    outp, fotos = sys.argv[1], sys.argv[2]
    os.makedirs(fotos, exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CH)
        R = {'recorrido': [await pasos(br, servir(V110), 110, fotos), await pasos(br, servir(V111), 111, fotos)], 'aviso': []}
        u = servir(V111)
        for lang in ('es', 'en'):
            for W in (390, 320):
                R['aviso'].append(await aviso(br, u, lang, W))
        await br.close()
    json.dump(R, open(outp, 'w'), ensure_ascii=False, indent=1)
    for r in R['recorrido']:
        print('== v', r['ver'], r['errores'][:2])
        for x in r['pasos']: print('  ', json.dumps(x, ensure_ascii=False)[:330])
    for a in R['aviso']:
        print('== aviso', a['lang'], a['W'], a['errores'][:2])
        for k in ('logro', 'logro+3.5s', 'logro+4.5s', 'normal+2.3s', 'normal+3.0s', 'largo'):
            print('  ', k, json.dumps(a[k], ensure_ascii=False)[:300])

if __name__ == '__main__':
    asyncio.run(main())
