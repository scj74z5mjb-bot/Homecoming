# Sonda del revisor · qué muestra HOY la v7.70.2 (proto/v7702-codigo) cuando lo anotado se pasa de lo básico · 28 oct 2026. Solo lee.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I sonda_pasado7702.py
# Datos de ejemplo «base» (lo básico ₡800,000, día de pago 24), PRO prendido, hoy 28 oct 2026, sin quincena.
# Caso 1: Recibos ₡500,000 + Comida ₡400,000 (₡100,000 de más en lo básico) + Gustitos ₡30,000 → en la v7.70 G = 30,000 + 100,000.
# Caso 2: lo mismo con Gustitos ₡700,000 (G pasa de free). Anota lo que se ve en Tu plata y en Hoy.
import os, json
from playwright.sync_api import sync_playwright
APP = os.environ['APP_HTML']; CR = '-06:00'
TX = "(s)=>{const e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim():null}"
CASOS = {'pasado_100mil': [('2026-10-25', 500000, 'rec'), ('2026-10-26', 400000, 'com'), ('2026-10-27', 30000, 'gus')],
         'pasado_de_free': [('2026-10-25', 500000, 'rec'), ('2026-10-26', 400000, 'com'), ('2026-10-27', 700000, 'gus')],
         'sin_gastos': []}
def main():
    out = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
        for nombre, gs in CASOS.items():
            ctx = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR', viewport={'width': 390, 'height': 900})
            pg = ctx.new_page(); errs = []
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.clock.set_fixed_time('2026-10-28T12:00:00' + CR); pg.goto('file://' + os.path.abspath(APP)); pg.wait_for_timeout(400)
            g = [{'id': 'x%d' % i, 'd': d, 'a': a, 'k': k, 'g': 'b' if k in ('com', 'pas', 'rec') else 'q', 'm': '', 'src': 'mano'} for i, (d, a, k) in enumerate(gs)]
            pg.evaluate("(g)=>{loadDemo('base');S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;S.lang='es';"
                        "S.pro={on:true,g:g,q:{on:false,a:0}};save(true);tab='savings';render(true);}", g); pg.wait_for_timeout(400)
            plata = pg.evaluate(TX, '#view')
            pg.evaluate("()=>{tab='today';render(true);}"); pg.wait_for_timeout(300)
            hoy = pg.evaluate(TX, '#view')
            free = pg.evaluate('()=>freeCash()'); sp = pg.evaluate('()=>proSpent()')
            m = lambda n: pg.evaluate('(n)=>money(n)', n)
            def corte(txt, palabra, n=60):
                i = txt.find(palabra); return txt[i:i + n] if i >= 0 else None
            out[nombre] = {'free': free, 'proSpent': sp, 'ess': pg.evaluate('()=>monthParts().ess'),
                           'tu_plata': {'por_semana': corte(plata, 'Por semana'), 'hasta_el': corte(plata, 'Hasta el'), 'gastaste': corte(plata, 'Gastaste'),
                                        'no_alcanza': corte(plata, 'No alcanza'), 'free_visible': m(free) in plata},
                           'hoy': {'free_visible': m(free) in hoy, 'gastaste': corte(hoy, 'Gastaste'), 'no_alcanza': corte(hoy, 'No alcanza')},
                           'errores_consola': errs[:5]}
            ctx.close()
        b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))
main()
