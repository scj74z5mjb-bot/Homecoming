"""t70-c04 · spec 6q.8 (la tanda de cajitas fuera del PRO, para todos) y 6q.6, en español y en inglés, a 320 y 390:

  1 A «Por día» sin «unos» en la cajita (la hoja sigue con «unos» hasta la v7.100; desde la v7.101, 6ba.8 4, titular «Redondeado» con «{amount} por día», sin «unos»); 4 A sav_lead; 5 A «Gastos del año» vacío sin título, con la línea de ejemplos;
  7 A «Monthly income»; 13 A el ahorro sin ahorro al mes: «Por apartar, lo que puedas» y la columna vacía; 23 A sin «Casa, comida…», sin
  «Una parte cada mes», sin «al mes» debajo del ahorro y sin la frase del ✓ en «Tu mes», que pasa al consejo «Tu mes» (ct_mn2_b);
  22 A «Ya pagué» de una compra a cuotas: solo la fecha; 24 A la sugerencia del aguinaldo sin «A {name}» cuando da ₡0;
  6q.6 ninguna «›» de cajita toca su rótulo; 25 B con 2 B (como C): en una pareja, si un rótulo va en 2 renglones el otro también (si tiene
  espacios) y los números a la misma altura, a 14 px o menos del texto (en Tu plata y en Hoy). Esto último falla con cc1b137 (A: «Por día» en 1 renglón con hueco).
Falla con la v7.66 (los textos de antes). Mutante: m52 (la frase del ✓ sigue en «Tu mes»).
6ad.3 (v7.87, «anotar gratis»): la frase del ✓ debajo del total de «Tu mes» (mn_o_hint, 70-Q1) y los consejos de Tu plata dependen de que haya tarjeta
(salario y lo básico), no del PRO. El estado de aquí (PRO apagado, ₡1,450,000 y lo básico ₡800,000) tiene tarjeta: «Tu mes» trae la frase y el consejo
«Tu mes» es ct_mn2p_b, sin ella (antes, 23 A: sin la frase en «Tu mes» y ct_mn2_b con ella). Sin tarjeta, como antes: lo mide t70-q1 (pro_sin_basico).
"""
import datetime
from _v770 import solo_este, est_pro, poner, reloj_de, deuda, money

H = datetime.date(2026, 10, 20)
LEE = r"""()=>{const v=document.getElementById('view'),tx=e=>e?e.innerText.replace(/\s+/g,' ').trim():null,po=document.getElementById('payOrder');
  const rows=[...po.querySelectorAll('.row-btn')].map(tx),fund=po.querySelector('[data-scroll=fundProg]');
  let toca=[];v.querySelectorAll('button.cajita').forEach(c=>{const e=c.querySelector('.eyebrow'),h=c.querySelector('.chev');if(!e||!h)return;const r=document.createRange();r.selectNodeContents(e);const R=[...r.getClientRects()];const hc=h.getBoundingClientRect();
    if(R.some(x=>x.right>hc.left-2&&x.bottom>hc.top&&x.top<hc.bottom))toca.push(tx(e));});
  return {lead:tx(v.querySelector('.lead')),day:tx(document.getElementById('mnDay')),rows,po:tx(po),fundAmt:fund?tx(fund.querySelector('.amt')):null,fundSub:fund?tx(fund.querySelector('small')):null,
    yh:!!v.querySelector('#yearlyCard h2'),yearly:tx(document.getElementById('yearlyCard')),tour:TIPS.savings().map(x=>x.b),toca,
    T:{lead:t('sav_lead'),about:t('day_about',{amount:''}).trim(),ess_s:t('mn_o_ess_s'),year_s:t('mn_o_year_s'),hint:t('mn_o_hint'),any:t('mn_o_fund_any_s'),inc:t('brk_income'),empty:t('yearly_empty'),yh:t('yearly_h'),eb:t('eb_yearly')}};}"""

# 25 B con 2 B (6q.8: «van como C»): en una pareja de cajitas lado a lado donde un rótulo va en 2 renglones, el otro también va en 2 (si tiene
# más de una palabra) y su número queda a 14 px o menos del texto (6m.2), a la misma altura que el de al lado. Antes (A) el rótulo corto quedaba
# en 1 renglón con un hueco de ~30 px debajo (70-Q24), lo que Wilmer no quiso el 14 oct («medían igual por fuera pero no por dentro»)
PARES = r"""()=>{const out=[];const lines=e=>{const r=document.createRange();r.selectNodeContents(e);const R=[...r.getClientRects()].filter(q=>q.width>=1);const T=[];R.forEach(q=>{if(!T.some(y=>Math.abs(y-q.top)<3))T.push(q.top);});return {n:T.length,bot:R.length?Math.max(...R.map(q=>q.bottom)):0};};
  document.querySelectorAll('#view .cajitas').forEach(g=>{const L=[...g.children].filter(x=>x.classList.contains('cajita')&&x.offsetParent!==null);const T=L.map(x=>x.getBoundingClientRect().top);
    const vistos=new Set();L.forEach((x,i)=>{if(vistos.has(i))return;const row=L.map((y,j)=>j).filter(j=>Math.abs(T[j]-T[i])<2);row.forEach(j=>vistos.add(j));if(row.length<2)return;
      out.push(row.map(j=>{const e=L[j].querySelector('.eyebrow'),n=L[j].querySelector('.num'),l=lines(e),txt=e.textContent.trim();return {t:txt,n:l.n,esp:/\s/.test(txt),gap:n?Math.round(n.getBoundingClientRect().top-l.bot):null,numTop:n?Math.round(n.getBoundingClientRect().top):null};}));});});return out;}"""


def pares_ok(filas):
    malos = []
    for f in filas:
        m = max(x['n'] for x in f)
        tops = {x['numTop'] for x in f if x['numTop'] is not None}
        if len(tops) > 1 and max(tops) - min(tops) > 1:
            malos.append(['numeros', f])
        if m >= 2 and any(x['esp'] and (x['n'] != m or (x['gap'] is not None and x['gap'] > 14)) for x in f):
            malos.append(['rotulos', f])
    return malos


async def caso(nueva):
    R = {}
    errs = []
    for lang in ('es', 'en'):
        for W in (320, 390):
            p = f'{lang}{W}_'
            ctx, pg, e = await nueva(W, 844, reloj=reloj_de(H))
            errs += e
            await poner(pg, est_pro([], on=False, lang=lang, yearly=[], fund={'balance': 0, 'monthly': 0, 'log': []},
                                    debts=[deuda('d1', 'Tarjeta', 'card', 300000, 30000, 25, apr=0)], budget=30000))
            await pg.evaluate("()=>{tab='savings';render();}"); await pg.wait_for_timeout(600)
            a = await pg.evaluate(LEE)
            T = a['T']
            R[f'info_{p}'] = {k: a[k] for k in ('day', 'rows', 'fundAmt', 'fundSub', 'yearly', 'toca')}
            R[f'ok_{p}4a'] = a['lead'] == {'es': 'Lo que te queda este mes.', 'en': 'What you have left this month.'}[lang]   # v7.83 · spec 6z.1 (tarjeta de Wilmer 30 oct 20:06:03Z); hasta la v7.82.1, «Lo que te queda y tu ahorro.»
            R[f'ok_{p}1a'] = a['day'] is not None and T['about'] not in a['day']
            R[f'ok_{p}5a'] = (not a['yh']) and T['yh'] not in a['yearly'] and T['empty'] in a['yearly'] and T['empty'] == {
                'es': 'Marchamo, Riteve, clases, regalos de diciembre.', 'en': 'Car tax, inspection, school start, December gifts.'}[lang]
            R[f'ok_{p}7a'] = a['rows'][0].startswith({'es': 'Te llega al mes', 'en': 'Monthly income'}[lang])
            R[f'ok_{p}13a'] = a['fundSub'] == T['any'] and a['fundAmt'] == '' and T['any'] == {'es': 'Por apartar, lo que puedas', 'en': 'To set aside, what you can'}[lang]
            # 6ad.3: con tarjeta (aunque el PRO esté apagado) la frase del ✓ va en «Tu mes» (antes 23 A: T['hint'] not in a['po'])
            R[f'ok_{p}23a'] = T['ess_s'] not in a['po'] and T['hint'] in a['po'] and T['year_s'] not in a['po']
            # 6ad.3: el consejo «Tu mes» es el del PRO listo, ct_mn2p_b, sin la frase (antes ct_mn2_b, que termina con ella)
            # v8, spec 6v8.29 (d): el consejo de «Tu mes» es rec_mn2p_b (antes ct_mn2p_b); la regla de 23a sigue: sin la frase del ✓. Falla con 8b298021
            R[f'ok_{p}23a_recorrido'] = a['tour'][1] == 'rec_mn2p_b' and await pg.evaluate("()=>!t('rec_mn2p_b').includes(t('mn_o_hint'))")
            R[f'ok_{p}chev'] = a['toca'] == []
            # 25 B como C, en Tu plata y en Hoy (a 320 las cajitas van en columna: no hay parejas)
            fp = await pg.evaluate(PARES)
            await pg.evaluate("()=>{tab='today';render();}"); await pg.wait_for_timeout(600)
            fh = await pg.evaluate(PARES)
            await pg.evaluate("()=>{tab='savings';render();}"); await pg.wait_for_timeout(500)
            R[f'info_{p}25b'] = {'tuplata': fp, 'hoy': fh}
            R[f'ok_{p}25b'] = pares_ok(fp) == [] and pares_ok(fh) == []
            if lang == 'es' and W == 390:
                R[f'ok_control_{p}25b_hay_dos_renglones'] = any(max(x['n'] for x in f) >= 2 for f in fp)
            # 1 A: la hoja «Por día» sigue con «unos»
            # v7.101 · spec 6ba.8 4 (Wilmer, 5 nov 07:16:17Z): la hoja «Por día» ya no dice «unos»: titular «Redondeado» con «{amount} por día» (el monto de dayAmount(), el mismo de la cajita de Tu plata) grande, sin «unos»; la cajita de Tu plata sigue sin «unos» (1 A de arriba)
            await pg.evaluate("()=>shPerDay()"); await pg.wait_for_timeout(500)
            hj = await pg.evaluate("()=>({txt:document.getElementById('sheetBody').innerText,big:(document.querySelector('#dayHero .big')||{}).textContent||'',round:(document.querySelector('#dayHero .mx-lab')||{}).textContent||'',want:t('day_per',{amount:money(dayAmount())}),wantRound:t('day_round')})")
            R[f'info_{p}1a_hoja'] = {'big': hj['big'], 'round': hj['round']}
            R[f'ok_{p}1a_hoja'] = hj['big'].strip() == hj['want'] and hj['round'].strip() == hj['wantRound'] and T['about'] not in hj['txt']
            await pg.evaluate("()=>closeSheet(true)")
            # 23 A con gastos del año y ahorro al mes: sin «Una parte cada mes» ni «al mes»
            await pg.evaluate("()=>{S.yearly=[{id:'y1',name:'Marchamo',amount:120000,month:12}];S.fund.monthly=60000;save();render();}"); await pg.wait_for_timeout(500)
            b = await pg.evaluate(LEE)
            R[f'ok_{p}23a_b'] = b['fundAmt'] == '−' + money(60000) and b['T']['year_s'] not in b['po'] and b['yh']
            await ctx.close()
    # 22 A y 24 A (en español)
    ctx, pg, e = await nueva(390, 844, reloj=reloj_de(datetime.date(2026, 12, 5)))
    errs += e
    await poner(pg, est_pro([], on=False, debts=[deuda('z', 'Zapatos', 'cuotas', 100000, 20000, 10)], budget=20000, aguinaldo=100000, aguiYear=2026,
                            essentials=10000, fund={'balance': 30000, 'monthly': 0, 'log': []}))
    s = await pg.evaluate("""async()=>{shPay('z');await new Promise(r=>setTimeout(r,500));const x=document.getElementById('ypSum').textContent;closeSheet(true);await new Promise(r=>setTimeout(r,300));return x;}""")
    R['info_22a'] = s
    R['ok_22a'] = s == await pg.evaluate("()=>fmtLong(localISO())")
    await pg.evaluate("()=>{S.debts=[{id:'t',name:'Tarjeta',type:'card',balance:0.4,apr:0,min:1,due:20,ins:0}];save();shIng(false);}"); await pg.wait_for_timeout(500)
    g = await pg.evaluate("()=>{const e=document.getElementById('ingSug');return e?[...e.querySelectorAll('.ing-r')].map(x=>x.innerText.replace(/\\s+/g,' ')):null;}")
    R['info_24a'] = g
    R['ok_24a'] = g is not None and len(g) == 2
    await ctx.close()
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('t70-c04', caso)
