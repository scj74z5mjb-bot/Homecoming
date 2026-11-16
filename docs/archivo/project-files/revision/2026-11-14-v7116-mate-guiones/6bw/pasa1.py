"""pasa1.py · céntimos: todo lo pagado pesa en «Del 1 al 15» por la regla (el 31 oct va en prev; el 3 nov vence el 5), pero ₡1 del redondeo
queda en la segunda; con el ahorro justo, la hoja dice «Pasá ₡1 de la otra quincena.». Lee la hoja «Por quincena» en pantalla."""
import asyncio, json, h
V, P_, E = h.deuda, h.pago, h.estado
e = E([V('v','Visa',0,20000,20), V('p','Préstamo',0,50000,5,type='loan')],
      [P_('a1','v','2026-10-31',100000.30), P_('a2','p','2026-11-03',50000.30)], fund=300000)
LEE = r"""()=>{tab='savings';render();try{shQuin()}catch(e){};const N=s=>(s||'').replace(/\s+/g,' ').trim();const s=document.getElementById('sheet');
 const caja=k=>{const x=document.getElementById('pfQB'+k);return x?[...x.querySelectorAll('.runway')].map(r=>N(r.innerText)):null};
 const q=document.getElementById('pfQNow');return {c1:caja(1),c2:caja(2),pasa:(N(s&&s.innerText).match(/Pasá [^.]*\./)||[null])[0],cajita:q?N(q.innerText):null}}"""
async def main():
    async with h.Apps({'v116': h.APP116, 'v115': h.APP115}) as A:
        for nm in ('v116','v115'):
            r = await A.medir(nm, e, '2026-11-05')
            await A.pg[nm].wait_for_timeout(300)
            s = await A.pg[nm].evaluate(LEE)
            print(nm, 'debt', r['p']['debt'], 'dA', r['q']['dA'], 'dB', r['q']['dB'], 'free', r['free'], json.dumps(s, ensure_ascii=False))
        print(A.errs)
asyncio.run(main())
