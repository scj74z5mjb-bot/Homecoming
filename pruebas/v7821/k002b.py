"""k002b · spec 6y.2, «los datos ya guardados»: una deuda con saldo entre 0 y ₡1 cuyo último pago YA trae «cero» queda en ₡0
igual («si ya tiene uno, no se toca»: el cero se queda como está, el saldo va a 0). Hallado por el revisor de entrega del 30 oct
(ceroFix salía antes de poner el saldo en 0). Falla con 1229e5ec (la deuda sigue en ₡0.40 en cada apertura).
Control: la misma deuda con un pago sin «cero» también queda en 0 y guarda 0.40. APP=carpeta de la app; CHROME del entorno."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
APP = os.environ.get('APP') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, '..', '..', 'app'))
if not APP.endswith('.html'):
    APP = os.path.join(APP, 'index.html')
KEY_JS = "Object.keys(localStorage).find(k=>{try{const o=JSON.parse(localStorage.getItem(k));return o&&Array.isArray(o.debts)}catch(e){return false}})"


async def abrir(b, cero):
    ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block')
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.clock.install(time='2026-10-30T10:00:00-06:00')
    await pg.goto('file://' + os.path.abspath(APP)); await pg.wait_for_timeout(400)
    await pg.evaluate("""(cero)=>{S=sample();S.onboarded=true;S.toured=true;const d=S.debts[0];d.balance=0.4;
      const p={id:'zz1',debt:d.id,date:'2026-10-20',total:5000,interest:0,ins:0};if(cero!==null)p.cero=cero;S.payments.push(p);save(true);}""", cero)
    await pg.reload(); await pg.wait_for_timeout(500)
    r = await pg.evaluate("""()=>{const o=JSON.parse(localStorage.getItem(""" + KEY_JS + """));const d=o.debts[0],L=o.payments.filter(p=>p.debt===d.id);
      return {saldo_guardado:d.balance,saldo_S:S.debts[0].balance,cero_ultimo:L[L.length-1].cero}}""")
    r['errores'] = errs
    await ctx.close()
    return r


async def main():
    R = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
        R['con_cero'] = await abrir(b, 0.3)
        R['sin_cero'] = await abrir(b, None)
        await b.close()
    c, s = R['con_cero'], R['sin_cero']
    R['ok_control_sin_cero_queda_en_0_y_guarda_040'] = s['saldo_guardado'] == 0 and s['saldo_S'] == 0 and s['cero_ultimo'] == 0.4
    R['ok_con_cero_queda_en_0'] = c['saldo_guardado'] == 0 and c['saldo_S'] == 0
    R['ok_con_cero_no_se_toca'] = c['cero_ultimo'] == 0.3
    R['ok_sin_errores'] = not c['errores'] and not s['errores']
    print(json.dumps(R, ensure_ascii=False, indent=1))
    malas = [k for k, v in R.items() if k.startswith('ok_') and v is not True]
    assert not malas, malas


asyncio.run(main())
