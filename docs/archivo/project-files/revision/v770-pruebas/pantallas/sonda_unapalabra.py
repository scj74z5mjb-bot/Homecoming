# Sonda del revisor (solo lee la app): ¿hay hoy alguna pareja de cajitas donde un rótulo de una sola palabra (sin espacios) quede en menos
# renglones que el de al lado? Es la excepción nueva de 25 B / 70-Q24 («Una sola palabra no se parte y queda con el alto del otro»).
# Mismo arranque que t70-c05 (datos de ejemplo, PRO prendido desde la pantalla, quincena, día de pago 30, dos gastos). Mide Tu plata, Hoy y
# las hojas con cajitas (también ¿Y si…?; y en cada fila, los números a la misma altura ±1 px), a 360, 375, 390 y 440, en español y en inglés, de día. Uso: PRUEBAS=…/pruebas, APP=…, desde pruebas/v770 en sys.path.
import os, sys, json
PRU = os.environ['PRUEBAS']; sys.path.insert(0, os.path.join(PRU, 'v770')); sys.path.insert(0, PRU)
from _v770 import solo_este, reloj_de, cargar_ejemplo, a_pestana, poner, est_pro
import datetime
H = datetime.date(2026, 10, 20)
PARES = r"""(sel)=>{const out=[];const lines=e=>{const r=document.createRange();r.selectNodeContents(e);const R=[...r.getClientRects()].filter(q=>q.width>=1);const T=[];R.forEach(q=>{if(!T.some(y=>Math.abs(y-q.top)<3))T.push(q.top);});return {n:T.length,bot:R.length?Math.max(...R.map(q=>q.bottom)):0};};
  document.querySelectorAll(sel+' .cajitas').forEach(g=>{const L=[...g.children].filter(x=>x.classList.contains('cajita')&&x.offsetParent!==null);const T=L.map(x=>x.getBoundingClientRect().top);
    const vistos=new Set();L.forEach((x,i)=>{if(vistos.has(i))return;const row=L.map((y,j)=>j).filter(j=>Math.abs(T[j]-T[i])<2);row.forEach(j=>vistos.add(j));if(row.length<2)return;
      out.push(row.map(j=>{const e=L[j].querySelector('.eyebrow');if(!e)return {t:'',n:0,esp:false,gap:null};const n=L[j].querySelector('.num'),l=lines(e),txt=e.textContent.trim();return {t:txt,n:l.n,esp:/\s/.test(txt),gap:n?Math.round(n.getBoundingClientRect().top-l.bot):null,top:n?Math.round(n.getBoundingClientRect().top):null};}));});});return out;}"""
HOJAS = [('porsemana', "shPxWeek()"), ('semana', "shWeek()"), ('quincena', "shQuin()"), ('ingreso', "shIng(false)"), ('ingreso_cambiar', "shIng(true)"),
         ('pro', "shPro()"), ('lobasico', "shEss()"), ('whatif', "shWhatIf()")]

def revisar(filas):
    malos, todos = [], []
    for f in filas:
        m = max(x['n'] for x in f)
        tops = [x['top'] for x in f if x.get('top') is not None]
        if len(tops) >= 2 and max(tops) - min(tops) > 1:
            malos.append(['numeros_a_distinta_altura'] + [(x['t'], x['n'], x['gap'], x.get('top')) for x in f])
        todos.append([(x['t'], x['n'], x['gap']) for x in f])
        if m >= 2 and any((not x['esp']) and x['t'] and x['n'] < m for x in f):
            malos.append([(x['t'], x['n'], x['gap']) for x in f])
    return malos, todos

async def caso(nueva):
    R = {'malos': {}, 'todos': {}}
    for lang in ('es', 'en'):
        for W, Hh in [(360, 640), (375, 667), (390, 844), (440, 956)]:
            p = f'{lang}-{W}'
            ctx, pg, e = await nueva(W, Hh, reloj=reloj_de(H), tema='light', locale='en-US' if lang == 'en' else 'es-CR')
            await poner(pg, est_pro([], on=False, lang=lang, theme='light'))
            await cargar_ejemplo(pg, 'base')
            await a_pestana(pg, 'savings')
            await pg.click('#view [data-action=pf-pro]'); await pg.wait_for_timeout(650)
            await pg.click('#sheetBody [data-action=pf-toggle]'); await pg.wait_for_timeout(800)
            await pg.evaluate("()=>shIng(true)"); await pg.wait_for_timeout(700)
            await pg.click('#sheetBody [data-action=pf-qm][data-v=q]'); await pg.wait_for_timeout(300)
            q1 = await pg.evaluate("()=>String(Math.round(S.salary*0.45))")
            await pg.fill('#sQ1', q1)
            await pg.click('#sheetBody [data-action=ing-save]'); await pg.wait_for_timeout(700)
            await pg.evaluate("()=>{closeSheet(true);S.payday=30;const f=freeCash();proAdd(Math.round(f*0.2),'gus','SODA LA ESQUINA','pegado');proAdd(Math.round(f*0.05),'','','mano');save();render();}")
            await pg.wait_for_timeout(700)
            for vista in ('savings', 'today'):
                await a_pestana(pg, vista); await pg.evaluate("()=>window.scrollTo(0,0)"); await pg.wait_for_timeout(600)
                m, t = revisar(await pg.evaluate(PARES, '#view'))
                R['todos'][f'{p}_{vista}'] = t
                if m: R['malos'][f'{p}_{vista}'] = m
            for nom, js in HOJAS:
                await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(250)
                await pg.evaluate(f"()=>{js}"); await pg.wait_for_timeout(800)
                m, t = revisar(await pg.evaluate(PARES, '#sheetBody'))
                R['todos'][f'{p}_{nom}'] = t
                if m: R['malos'][f'{p}_{nom}'] = m
            await ctx.close()
    R['ok_ninguna_una_palabra_corta'] = R['malos'] == {}
    return R

if __name__ == '__main__':
    solo_este('sonda_unapalabra', caso)
