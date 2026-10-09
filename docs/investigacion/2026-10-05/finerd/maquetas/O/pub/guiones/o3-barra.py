# O3 (9 oct) · P2-4: la barra del ahorro de emergencia no vuelve a 0 cuando la pantalla se redibuja (por ejemplo al tocar «Ya pagué»).
# Mide el ancho de la barra cada cuadro durante 1,4 s después de (a) render() y (b) pagar desde «Pagos de este mes». Falla si baja de la mitad de su ancho final.
# Uso: APP=O python3 o3-barra.py   (también APP=N y APP=v757 para ver que ahí pasa)
import sys, os, asyncio
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o_comun import *
APP = os.environ.get('APP', 'O')
MUEST = """(ms)=>new Promise(res=>{const f=()=>{const e=document.querySelector('#view .fundbar i');return e?e.getBoundingClientRect().width/e.parentElement.getBoundingClientRect().width:-1;};const m=[];const t0=performance.now();const tick=()=>{m.push(f());if(performance.now()-t0<ms)requestAnimationFrame(tick);else res(m);};tick();})"""
async def main(b):
    res = {}
    for W in (390, 320):
        ctx, pg = await abrir(b, APP, W, 844, 'light', pildora=False)
        await pg.evaluate("S.fund.balance=Math.max(S.fund.balance,400000);save()")
        await ir(pg, 'savings', 1800)
        fin = await pg.evaluate(MUEST, 100); fin = fin[-1]
        # (a) redibujar la pantalla
        await pg.evaluate("render()"); m = await pg.evaluate(MUEST, 1400)
        res[f'{W}/render'] = (round(min(m), 3), round(m[-1], 3))
        # (b) pagar de verdad desde «Pagos de este mes» (O) o desde la hoja de la deuda (N, v757): el pago tiene que quedar anotado
        n0 = await pg.evaluate("S.payments.length")
        await pg.evaluate("shMonth()" if APP == 'O' else "(()=>{const x=monthPayments().find(y=>!y.paid);shPay(x.d.id,Math.round(x.amount));})()")
        await pg.wait_for_timeout(500)
        await pg.evaluate("(()=>{const b=document.querySelector('#mYa')||document.querySelector('#sheet [data-action=pay-confirm]');if(b)b.click();if(document.querySelector('#sheet [data-action=pay-confirm]'))document.querySelector('#sheet [data-action=pay-confirm]').click();})()")
        m = await pg.evaluate(MUEST, 1400)
        if APP == 'O':
            await pg.evaluate("(()=>{const b=document.querySelector('#sheet [data-action=pay-confirm]');if(b)b.click();})()"); m = m + await pg.evaluate(MUEST, 1400)
        n1 = await pg.evaluate("S.payments.length")
        res[f'{W}/pagar'] = (round(min(m), 3), round(m[-1], 3)); res[f'{W}/pagos'] = (n0, n1)
        # (c) cambia el valor (agregué al ahorro): la barra sube desde donde estaba, sin pasar por 0
        await pg.evaluate("closeSheet(true);S.fund.balance=S.fund.balance+Math.round(S.essentials*0.4);save();render()")
        m = await pg.evaluate(MUEST, 1400); res[f'{W}/cambia'] = (round(min(m), 3), round(m[-1], 3))
        # (d) entrar a la pestaña desde otra: sigue arrancando de 0 (la animación de siempre)
        await pg.evaluate("tab='today';render()"); await pg.wait_for_timeout(300)
        await pg.evaluate("tab='savings';render()"); m = await pg.evaluate(MUEST, 1400); res[f'{W}/entrar'] = (round(min(m), 3), round(m[-1], 3))
        res[f'{W}/ancho-final-antes'] = round(fin, 3)
        res[f'{W}/errs'] = sorted(set(pg.errs))[:2]
        await ctx.close()
    mal = [k for k, v in res.items() if k.endswith(('render', 'pagar', 'cambia')) and v[0] < v[1] * .5 and not (k.endswith('cambia') and v[0] < .3 and False)]
    mal += [k for k, v in res.items() if k.endswith('pagos') and v[1] <= v[0]]  # el pago tiene que haberse anotado
    mal += [k for k, v in res.items() if k.endswith('entrar') and v[0] > .2]  # entrar a la pestaña sigue animando desde 0
    print('copia:', APP, res); print('FALLA (la barra baja a 0)' if mal else 'OK', mal)
    return not mal
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
