"""t70-p6 · spec 6q.9 a (P6 A; C1 de la revisión de la v7.65): «Ya pagué» de una compra a cuotas con un pago mayor que el saldo.

Con pr > saldo + 0,5 (cuando «Anotar el pago» no va a anotar): las dos cajitas dicen «—», no sale «Sin intereses: todo lo que pagás baja la
deuda.» y queda el aviso rojo. Controles: el saldo justo y el saldo + 0,4 (las cajitas con número y la frase); un préstamo con un pago mayor
(no cambia). En español y en inglés.
Falla con la v7.66 (ab39654): las cajitas dicen el saldo y la frase sigue. Mutante: m42 (sin «—»), m43 (la frase sigue).
"""
import datetime
from _v770 import solo_este, est_pro, deuda, poner, reloj_de

H = datetime.date(2026, 10, 20)
Z = deuda('z', 'Zapatos', 'cuotas', 100000, 20000, 10)
P = deuda('p', 'Préstamo', 'loan', 100000, 20000, 25, apr=24)
LEE = r"""async([id,v])=>{shPay(id);await new Promise(r=>setTimeout(r,500));const e=document.getElementById('pTotal');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));
  await new Promise(r=>setTimeout(r,300));const n=i=>{const x=document.querySelector('#'+i+' .num');return x?x.textContent:null;};
  const o={B:n('ypB'),H:n('ypH'),over:document.getElementById('pOver').textContent.trim(),warn:document.getElementById('pWarn').textContent.trim(),hint:t(debtType(S.debts.find(d=>d.id===id))==='cuotas'?'pay_hint_cuo':'pay_hint')};
  closeSheet(true);await new Promise(r=>setTimeout(r,400));return o;}"""


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
        await poner(pg, est_pro([], on=False, debts=[Z, P], budget=40000, lang=lang))
        mas = await pg.evaluate(LEE, ['z', '150000'])
        justo = await pg.evaluate(LEE, ['z', '100000'])
        casi = await pg.evaluate(LEE, ['z', '100000.4'])
        loan = await pg.evaluate(LEE, ['p', '150000'])
        R[f'info_{lang}'] = {'mas': mas, 'justo': justo, 'casi': casi, 'prestamo': loan}
        R[f'ok_{lang}_mas'] = mas['B'] == '—' and mas['H'] == '—' and mas['over'] == '' and mas['warn'] != ''
        R[f'ok_{lang}_justo'] = justo['B'] not in ('—', None) and justo['over'] == justo['hint'] and justo['warn'] == ''
        R[f'ok_{lang}_casi'] = casi['B'] not in ('—', None) and casi['over'] == casi['hint'] and casi['warn'] == ''
        R[f'ok_{lang}_prestamo'] = loan['B'] not in ('—', None)
        R[f'errores_{lang}'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-p6', caso)
