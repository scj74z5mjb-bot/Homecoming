import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.58 · «de las que anotaste» (cierre de v7.57, 1): lo que v758test no mira, la rama «más cara», con compras a cuotas, y el inglés (usa assert).
# Pasa con v7.58 y falla con v7.57 (no existen las claves _onb).
import asyncio,json
from playwright.async_api import async_playwright
HOY='2026-10-02T10:00:00-06:00'
def D(i,n,bal,apr,mn,tp='card',onb=False):
    d={'id':i,'name':n,'type':tp,'balance':bal,'apr':apr,'min':mn,'due':5,'ins':0}
    if onb: d.update(onb=True,aprAssumed=True)
    return d
def ONBR(debts,falta,apr=20,mn=10000):
    # la deuda de la bienvenida dice el total (lo anotado + lo que falta); dropOnb la deja en «Faltan de anotar» con lo que falta (spec 6l Q)
    tot=sum(d['balance'] for d in debts)+falta
    return [D('o','Todas mis deudas',tot,apr,mn,'loan',True)]+debts
READ="(()=>({h1:document.querySelector('.wz-sug h1').textContent,why:document.querySelector('.wz-why').textContent,b:[...document.querySelectorAll('.wz-sug [data-action=wiz-choose]')].map(e=>e.textContent)}))()"
async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx=await b.new_context(viewport={'width':390,'height':844},locale='es-CR',timezone_id='America/Costa_Rica')
    pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.clock.set_fixed_time(HOY); await pg.goto(APP); await pg.wait_for_timeout(300)
    async def paso4(debts,budget,lang='es',pick=None,plan=False):
      # pick: ver el otro camino sin elegirlo (solo las pruebas, wiz.picked)
      await pg.evaluate("closeSheet();wiz=null;S=sample();S.onboarded=true;S.toured=true;S.lang='%s';S.debts=%s;S.payments=[];S.budget=%d;S.planDone=%s;dropOnb();save();tab='debts';render();wizOpen();wiz.step=4;%srender()"%(lang,json.dumps(debts,ensure_ascii=False),budget,'true' if plan else 'false',("wiz.pick='%s';wiz.picked=true;"%pick) if pick else ''))
      await pg.wait_for_timeout(350)
      r=await pg.evaluate(READ); r['why']=r['why'].replace('\xa0',' '); return r
        # A · bola de nieve: «Faltan de anotar» (150,000) es más pequeña que Tarjeta (400,000) que se sugiere
    a=await paso4(ONBR([D('a','Tarjeta',400000,20,20000),D('b','Préstamo',900000,36,30000,'loan')],150000),120000,pick='snowball')
    assert a['why'].startswith('Es la más pequeña de las que anotaste: la ves en cero en '),a
    # B · avalancha: «Faltan de anotar» es más pequeña que la tuya (150,000 contra 900,000) y su tasa (10 %) no es la de arriba: la tasa de arriba (36 %) es clara y sigue «de las que anotaste».
    #     v7.61: «36%» sin espacio (punto 16). Con «Faltan de anotar» al 45 % (supuesto, la tasa de arriba no es clara) la frase es solo el ahorro (punto 8, ver B3)
    bb=await paso4(ONBR([D('a','Tarjeta',400000,20,20000),D('b','Préstamo',900000,36,30000,'loan')],150000,10),120000,pick='avalanche')
    assert bb['why'].startswith('Es la que cobra más intereses de las que anotaste (36% al año).'),bb
    # B2 · en inglés
    be=await paso4(ONBR([D('a','Card',400000,20,20000),D('b','Loan',900000,36,30000,'loan')],150000,10),120000,'en','avalanche')
    assert be['why'].startswith('It charges the most interest of the ones you logged (36% a year).'),be
    # B3 · v7.61 punto 8: con «Faltan de anotar» al 45 % (supuesto alto) la tasa de arriba no es clara: solo el ahorro, sin el porqué
    b3=await paso4(ONBR([D('a','Tarjeta',400000,20,20000),D('b','Préstamo',900000,36,30000,'loan')],150000,45),120000,pick='avalanche')
    assert b3['why'].startswith('Te ahorra ₡') and 'cobra más intereses' not in b3['why'],b3
    b3e=await paso4(ONBR([D('a','Card',400000,20,20000),D('b','Loan',900000,36,30000,'loan')],150000,45),120000,'en','avalanche')
    assert b3e['why'].startswith('It saves you ₡') and 'charges the most interest' not in b3e['why'],b3e
    ae=await paso4(ONBR([D('a','Card',400000,20,20000),D('b','Loan',900000,36,30000,'loan')],150000),120000,'en','snowball')
    assert ae['why'].startswith('It is the smallest of the ones you logged: you see it at zero in '),ae
    # C · control: sin «Faltan de anotar» el texto es el de siempre
    c=await paso4([D('a','Tarjeta',400000,20,20000),D('b','Préstamo',900000,36,30000,'loan')],120000,pick='snowball')
    assert 'anotaste' not in c['why'] and c['why'].startswith('Es la más pequeña: la ves en cero en '),c
    c2=await paso4([D('a','Tarjeta',400000,20,20000),D('b','Préstamo',900000,36,30000,'loan')],120000,pick='avalanche')
    assert 'anotaste' not in c2['why'] and c2['why'].startswith('Cobra más intereses (36% al año).'),c2   # v7.61 punto 16: sin espacio antes de «%»; v7.65 (6n.9 g): frase corta
    # D · con una compra a cuotas viva: las dos aclaraciones juntas, sin frases armadas con pedazos (una clave por frase)
    d=await paso4(ONBR([D('a','Tarjeta',400000,20,20000),D('b','Préstamo',900000,36,30000,'loan'),D('c','Zapatos',30000,0,10000,'cuotas')],150000),150000,pick='snowball')
    assert 'de las que anotaste, sin contar las compras a cuotas' in d['why'],d
    # E · las claves: 15 por idioma, mismos {marcadores}
    k=await pg.evaluate("(()=>{const f=l=>Object.keys(I18N[l]).filter(k=>/^wz4_why_.*_onb$/.test(k)).sort();const ph=(l,k)=>(I18N[l][k].match(/\\{\\w+\\}/g)||[]).sort().join();const es=f('es'),en=f('en');return {n:es.length,same:es.join()===en.join(),ph:es.every(k=>ph('es',k)===ph('en',k)),all:es.every(k=>/de las que anotaste/i.test(I18N.es[k])&&/of the ones you logged/i.test(I18N.en[k]))}})()")
    assert k['n']==15 and k['same'] and k['ph'] and k['all'],k
    # F · regla 6: un nombre con HTML no se ejecuta en la frase (esta rama no lleva nombre, pero el título del paso 4 sí)
    x=await paso4(ONBR([D('a','<u>Tarjeta</u>',400000,20,20000),D('b','Préstamo',900000,36,30000,'loan')],150000),120000,pick='snowball')
    assert await pg.evaluate("!document.querySelector('.wz-sug u')") and '<u>' in x['h1'],x
    assert not errs,errs
    print(json.dumps({'ok':True,'A':a['why'],'B':bb['why'],'D':d['why'],'claves':k},ensure_ascii=False,indent=1))
    await b.close()
asyncio.run(main())
