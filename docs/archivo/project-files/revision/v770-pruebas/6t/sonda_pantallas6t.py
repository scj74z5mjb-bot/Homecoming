# Sonda del revisor · spec 6t.2 por la pantalla · 28 oct 2026. Solo lee la app.
# Uso: APP_HTML=/ruta/app/index.html CHROME=/ruta/chrome python3 -I sonda_pantallas6t.py
# Datos de ejemplo («base»), PRO y quincena, 28 oct 2026. Toca «Ya lo pagué» en Regalos de diciembre y lee Hoy, Tu plata, la hoja del gasto
# (cajita «Al mes» y la frase) y la fila de la lista, en español y en inglés. Después marca los tres gastos como pagados y mira si «Tu mes»
# todavía tiene la fila «Gastos del año». No decide nada: anota lo que se ve.
import os, sys, json
from playwright.sync_api import sync_playwright
APP = os.environ['APP_HTML']; CR = '-06:00'
TX = "(s)=>{const e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim():null}"
def main():
    out = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
        for lang in ('es', 'en'):
            ctx = b.new_context(timezone_id='America/Costa_Rica', locale='es-CR', viewport={'width': 390, 'height': 900})
            pg = ctx.new_page(); errs = []
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.clock.set_fixed_time('2026-10-28T12:00:00' + CR); pg.goto('file://' + os.path.abspath(APP)); pg.wait_for_timeout(400)
            pg.evaluate("(l)=>{loadDemo('base');S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;S.lang=l;"
                        "S.pro={on:true,g:[],q:{on:true,a:Math.round(S.salary*0.45)}};save(true);tab='savings';render(true);}", lang); pg.wait_for_timeout(300)
            R = {}
            def leer(et):
                pg.evaluate("()=>{closeSheet(true);tab='today';render(true);}"); pg.wait_for_timeout(300)
                hoy = pg.evaluate(TX, '#view')
                pg.evaluate("()=>{tab='savings';render(true);}"); pg.wait_for_timeout(300)
                plata = pg.evaluate(TX, '#view')
                fila = pg.evaluate(TX, '#yearlyCard .row-btn[data-id="y3"]')
                pg.evaluate("()=>shYearlyView('y3')"); pg.wait_for_timeout(400)
                hoja = {'frase': pg.evaluate(TX, '#sheetBody .hint'), 'cajitas': pg.evaluate("()=>[...document.querySelectorAll('#yvCajitas .cajita')].map(c=>c.textContent.replace(/\\s+/g,' ').trim())")}
                pg.evaluate("()=>closeSheet(true)"); pg.wait_for_timeout(200)
                R[et] = {'free': pg.evaluate('()=>freeCash()'), 'yr': pg.evaluate('()=>monthParts().yr'), 'q': pg.evaluate('()=>{const q=proQuin();return q?[q.y1,q.y2]:null}'),
                         'hoy_tiene_28708': '28,708' in hoy, 'hoy_tiene_18708': '18,708' in hoy, 'plata_tiene_28708': '28,708' in plata, 'plata_tiene_18708': '18,708' in plata,
                         'hoy_free_visible': pg.evaluate("(n)=>money(n)", pg.evaluate('()=>freeCash()')) in hoy, 'fila_lista_y3': fila, 'hoja_y3': hoja}
            leer('antes')
            pg.evaluate("()=>shYearlyView('y3')"); pg.wait_for_timeout(400)
            pg.locator('#sheetBody [data-action="yearly-paid"]').first.click(); pg.wait_for_timeout(500)
            leer('despues_de_pagar_regalos')
            pg.evaluate("()=>{S.yearly.forEach(y=>{y.paid='2026-10-28'});save(true);tab='savings';render(true);}"); pg.wait_for_timeout(300)
            R['todos_pagados'] = {'yr': pg.evaluate('()=>monthParts().yr'), 'fila_tu_mes_gastos': pg.evaluate("()=>!!document.querySelector('#payOrder [data-scroll=\"yearlyCard\"]')"),
                                  'cajita_tarjeta': pg.evaluate(TX, '#yearlyCaj .num')}
            R['errores_consola'] = errs[:5]; out[lang] = R; ctx.close()
        b.close()
    print(json.dumps(out, ensure_ascii=False, indent=1))
main()
