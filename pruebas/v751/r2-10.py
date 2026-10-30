import os as _os
APP='file://'+_os.path.abspath(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'))
CHROME=_os.environ.get('CHROME') or None
# v7.51 · R2-10 y R6-06 (docs/investigacion/2026-09-30/revision-codigo): regla 7, frases armadas en el código.
# Tres frases se veían bien pero no salían enteras del diccionario: «llegás en noviembre 2026» (sav_goal, when),
# «miércoles 30 de setiembre» (fmtDate) y «₡17,500 al mes» (gastos del año). Con v7.50 esta prueba falla.
# Cómo: envuelve t() y guarda cada frase que devuelve; lo que se ve en pantalla tiene que ser una de ellas, en ES y en EN.
# v7.64 (spec L32 4b-a): la frase larga de la meta (sav_goal, con el mes) ya no está en la tarjeta del ahorro; sale en la hoja de la cajita «Siguiente paso» (#savNext).
# v7.66.2 (spec 6r.4 a y p): la hoja ya no tiene la frase: el mes va en la cajita «Llegás», en corto (date_my_short con months_abbr) y con la
# primera letra en mayúscula (6p.7). Se lee esa cajita; lo que se pide de la regla 7 es lo mismo: el texto sale entero de t() (date_my_short),
# y lo único que hace el código es la mayúscula de la primera letra, como en la cajita «Mes» del gasto del año.
import asyncio,json
from playwright.async_api import async_playwright

async def main():
  R={}
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path=CHROME)
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='es-CR'); pg=await ctx.new_page(); errs=[]
    await pg.clock.install(time='2026-09-30T10:00:00-06:00')
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    await pg.goto(APP); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('base');S.toured=true;save();render()"); await pg.wait_for_timeout(300)
    # t() envuelta: toda frase que sale del diccionario queda anotada
    await pg.evaluate("window.__T=[];const _t=t;t=function(k,v){const r=_t(k,v);__T.push(r);return r;};0")
    for lang in ('es','en'):
      await pg.evaluate("l=>{S.lang=l;save();__T.length=0;tab='today';render();}",lang); await pg.wait_for_timeout(300)
      lead=await pg.evaluate("document.querySelector('#view .lead').textContent.trim()")
      await pg.evaluate("tab='progress';render()"); await pg.wait_for_timeout(300)  # v7.82 · spec 6w.6: el ahorro pasó a Progreso
      await pg.click('#savNext'); await pg.wait_for_timeout(400)
      goal=await pg.evaluate("[...document.querySelectorAll('#sheetBody .cajita')].map(c=>c.querySelector('.num')).filter(Boolean).map(e=>e.textContent).find(x=>/2026|2027|2028/.test(x))||''")
      await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
      rows=await pg.evaluate("tab='savings';render();shYrList();[...document.querySelectorAll('#sheet .row-btn[data-action=yearly-view] .amt small')].map(e=>e.textContent.trim())")  # v7.82 · spec 6w.7: las filas, en su pantalla
      await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(300)
      T=await pg.evaluate("__T.slice()")
      # lo que se espera ver, calculado con las mismas funciones de la app (el texto visible no cambia)
      esp=await pg.evaluate("""()=>{const d=today();const days=t('days').split(',');const w=days[(d.getDay()+6)%7],m=monthName(d.getMonth());
        const f=S.fund.balance,e=S.essentials;const miss=Math.ceil(e-f<=0?e*2-f<=0?e*3-f:e*2-f:e-f);const n=Math.ceil(miss/S.fund.monthly);const g=today();g.setDate(1);g.setMonth(g.getMonth()+n);
        const ws=t('months_abbr').split(',')[g.getMonth()]+' '+g.getFullYear(); /* v7.66.2 · 6r.4 a: el mes corto de la cajita «Llegás» */
        return {date:S.lang==='es'?w+' '+d.getDate()+' de '+m:w+', '+m+' '+d.getDate(), when:ws.charAt(0).toUpperCase()+ws.slice(1), when_t:ws,
          permo:S.yearly.map(y=>money(y.amount/12)+' '+(S.lang==='es'?'al\u00a0mes':'a\u00a0month'))};}  /* spec 6l R: per_mo_amt lleva espacio duro en «al mes» / «a month» (no se ve) */""")
      R[lang]={'lead':lead,'goal':goal,'rows':rows,'esperado':esp,'frases_t':len(T)}
      assert esp['date'] in lead,(lang,lead,esp)
      assert esp['when'] in goal,(lang,goal,esp)
      assert rows and all(x in rows for x in esp['permo']),(lang,rows,esp)
      # regla 7: cada pedazo visible salió entero de t()
      R[lang]['en_t']={'date':esp['date'] in T,'when':esp['when_t'] in T,'permo':[x in T for x in esp['permo']]}
      assert esp['date'] in T,(lang,'fmtDate armada en el código',esp['date'])
      assert esp['when_t'] in T,(lang,'el mes de «Llegás» armado en el código',esp['when_t'])
      for x in esp['permo']: assert x in T,(lang,'«al mes» pegado en el código',x)
    # el código ya no arma esas frases
    src=open(_os.path.join(_os.path.dirname(__file__),'..','..','app','index.html'),encoding='utf-8').read()
    R['codigo']={'de_en_fmtDate':'} de ${m}' in src,'when_pegado':"monthName(d.getMonth())+' '+d.getFullYear()" in src,'per_mo_pegado':"+' '+t('per_mo_short')" in src}
    assert not any(R['codigo'].values()),R['codigo']
    R['errores']=errs
    assert not errs,errs
    await ctx.close(); await b.close()
  print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
