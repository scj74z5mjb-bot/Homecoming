#!/usr/bin/env python3
# Saca de la app de verdad (v7.60) los pedazos de pantalla y los números de los datos de ejemplo («base») y los deja en
# datos-app.json. Así las maquetas de la página son el marcado y los montos de la app, no una copia hecha a mano.
#
#   python capturar.py --app RUTA/index.html --pro RUTA/presupuesto.html [--salida datos-app.json]
#
# - La app se abre desde una copia en el scratchpad (git show origin/proto/v760:app/index.html). No se toca app/.
# - Reloj fijo: 8 oct 2026, 15:00. Datos: loadDemo('base'). Idioma español, día.
# - Nunca se imprime la línea «const WEBP=» ni un src de imagen: cada <img> con arte de la app se cambia por
#   <img data-art="clave"> y cada <image href> de un sticker por «@@clave@@» (build.py pone el dibujo).
# - Los id se vuelven clases «i-nombre» (en la página hay muchas maquetas y un id no puede repetirse).
import argparse, datetime, json, os, re, sys
from playwright.sync_api import sync_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
ap = argparse.ArgumentParser()
ap.add_argument('--app', required=True)
ap.add_argument('--pro', required=True)
ap.add_argument('--salida', default=os.path.join(AQUI, 'datos-app.json'))
ap.add_argument('--maqN', default=None, help='copia de la app de la maqueta N (lenguaje aprobado): de ahí salen la fila «¿Cómo funciona…?» al final y las frases que la v7.60 todavía no trae')
ap.add_argument('--dic', default=None, help='dónde guardar el diccionario en español (v7.60 y maqueta N)')
args = ap.parse_args()

JS_LIMPIAR = r'''
(() => {
  const rev = {};
  for (const k of Object.keys(WEBP)) for (const m of Object.keys(WEBP[k])) rev[WEBP[k][m]] = k;
  const usadas = new Set();
  window.__limpiar = (el) => {
    const c = el.cloneNode(true);
    const todos = [c, ...c.querySelectorAll('[id]')];
    todos.forEach(e => { if (e.id && !e.closest('svg')) { e.classList.add('i-' + e.id); e.removeAttribute('id'); } });   // los id de adentro de un SVG se quedan: los clip-path los nombran
    c.querySelectorAll('img').forEach(i => {
      const k = rev[i.getAttribute('src')];
      if (!k) throw new Error('imagen sin clave: ' + (i.className || i.parentElement.className));
      usadas.add(k);
      i.removeAttribute('src');
      i.setAttribute('data-art', k);
    });
    c.querySelectorAll('image').forEach(i => {
      const h = i.getAttribute('href');
      const k = rev[h];
      if (!k) throw new Error('image sin clave');
      usadas.add(k);
      i.setAttribute('href', '@@' + k + '@@');
    });
    c.querySelectorAll('[data-roll]').forEach(e => e.removeAttribute('data-roll'));
    c.querySelectorAll('.bar i[data-w]').forEach(e => { e.style.width = e.getAttribute('data-w'); e.removeAttribute('data-w'); });
    c.querySelectorAll('[style*="--r:"]').forEach(e => e.classList.remove('drop'));
    c.querySelectorAll('.drop').forEach(e => e.classList.remove('drop'));
    return c.outerHTML;
  };
  window.__usadas = () => [...usadas];
})()
'''

JS_VALORES = r'''
() => {
  const mp = monthPayments(), p = monthParts(), pd = paydays(), J = jarState();
  const L = achievements(), nx = achNext(L), got = achEarnedOrder(L);
  const paid = principalPaid(), start = startingDebt();
  const e = S.essentials, f = S.fund.balance;
  const steps = [[e * 12 / 52], [e], [e * 2], [e * 3]], nxt = steps.find(x => f < x[0] - .005);
  const fm = p.fund;
  const d = new Date(pd.next);
  return {
    left: money(freeCash()), leftN: freeCash(), week: money(weekAmount()), weekN: weekAmount(),
    inc: money(p.inc), incN: p.inc, ess: money(p.ess), essN: p.ess, debt: money(p.debt), debtN: p.debt,
    fundMo: money(fm), fundMoN: fm, yr: money(p.yr), yrN: Math.round(p.yr),
    salida: money(p.ess + p.debt + fm + p.yr), salidaN: p.ess + p.debt + fm + p.yr,
    fundBal: money(f), fundBalN: f, monthsTxt: monthsText(f / e), months3: money(Math.ceil(nxt ? nxt[0] : e * 3)), months3N: Math.ceil(nxt ? nxt[0] : e * 3),
    missing: money(Math.ceil((nxt ? nxt[0] : e * 3) - f)), missingN: Math.ceil((nxt ? nxt[0] : e * 3) - f),
    daysToPay: Math.round((pd.next - pd.last) / 864e5) - Math.round((new Date(2026, 9, 8) - pd.last) / 864e5),
    payday: pd.next.getUTCDate(),
    hours: J.h, jarNext: t('ms_' + J.next), jarLeft: J.need - J.have, jarNeed: J.need, jarHave: J.have, jarPrev: J.prev, jarFill: J.fill, jarNextH: J.next,
    pct: (start > 0 ? paid / start * 100 : 0).toFixed(0), paid: money(paid), start: money(start),
    album: t('ach_count', {done: got.length, total: ACH.length}),
    pays: S.payments.length,
    mp: mp.map(x => ({name: x.d.name, amount: x.amount, amountTxt: money(x.amount), due: x.d.due, paid: x.paid, id: x.d.id})),
    lang: S.lang, hourly: hourly(),
    stkNext: nx.map(a => ({id: a.id, name: t('ach_' + a.id), prog: achProgText(a)})),
  };
}
'''

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME)
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=1, color_scheme='light', reduced_motion='reduce', locale='es-CR')
    pg = ctx.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'ERR_FILE_NOT_FOUND' not in m.text else None)
    pg.clock.install(time=datetime.datetime(2026, 10, 8, 15, 0, 0))
    pg.goto('file://' + os.path.abspath(args.app))
    pg.wait_for_timeout(800)
    pg.evaluate("""()=>{loadDemo('base');S.lang='es';S.theme='light';S.toured=true;S.tips={money:true,savings:true,progress:true,debts:true,today:true};S.nameAsked=true;save(true);}""")
    pg.reload(); pg.wait_for_timeout(900)
    pg.evaluate(JS_LIMPIAR)
    out = {'frag': {}}
    pg.evaluate("()=>{tab='savings';render();}"); pg.wait_for_timeout(1500)
    for k, sel in (('moneyCard', '#moneyCard'), ('payOrder', '#payOrder'), ('fundCard', '#fundCard'), ('moneyTip', '#moneyTip'), ('yearlyCard', '#yearlyCard'),
                   ('aguiCard', '#view section.card:last-of-type')):
        out['frag'][k] = pg.evaluate("(s)=>__limpiar(document.querySelector(s))", sel)
    # la hoja «Pagos de este mes»
    pg.locator('#payOrder button[data-action="month"]').first.click(); pg.wait_for_timeout(900)
    out['frag']['sheetMes'] = pg.evaluate("()=>__limpiar(document.querySelector('#sheetBody'))")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    pg.evaluate("()=>{shEss()}"); pg.wait_for_timeout(700)
    out['frag']['sheetEss'] = pg.evaluate("()=>__limpiar(document.querySelector('#sheetBody'))")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    out['frag']['tourTop'] = pg.evaluate("()=>__limpiar(document.querySelector('#view .door.how'))")
    out['titulos'] = {'plata': pg.evaluate("()=>document.querySelector('#view h1').textContent"), 'plataLead': pg.evaluate("()=>document.querySelector('#view .lead').textContent")}
    pg.evaluate("()=>{tab='progress';render();}"); pg.wait_for_timeout(1500)
    for k, sel in (('jarHero', '#jarHero'), ('stkCard', '#stkCard'), ('paysCard', '#paysCard')):
        out['frag'][k] = pg.evaluate("(s)=>__limpiar(document.querySelector(s))", sel)
    # la hoja del camino y la del ahorro (por si una opción las muestra)
    pg.evaluate("()=>{shWay();}"); pg.wait_for_timeout(700)
    # el sticker de «Una deuda menos» (debt1): el que se gana al dejar una deuda en cero; el mismo dibujo que la app le pone
    out['frag']['stickerDeuda'] = pg.evaluate("()=>{const a=ACH.find(x=>x.id==='debt1'),i=ACH.indexOf(a),d=document.createElement('div');d.innerHTML='<span class=\"ach-stk\">'+stickerFR(a,i,'m')+'</span>';return __limpiar(d.firstElementChild)}")
    out['titulos']['stickerDeuda'] = pg.evaluate("()=>t('ach_debt1')")
    out['frag']['sheetWay'] = pg.evaluate("()=>__limpiar(document.querySelector('#sheetBody'))")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    out['titulos']['progreso'] = pg.evaluate("()=>document.querySelector('#view h1').textContent")
    out['val'] = pg.evaluate(JS_VALORES)
    # el aguinaldo (si el ejemplo lo trae) y el nombre de la deuda mayor
    out['val']['agui'] = pg.evaluate("()=>S.aguinaldo||0")
    out['val']['fundLogN'] = pg.evaluate("()=>fundLog().length")
    out['val']['debts'] = pg.evaluate("()=>S.debts.map(d=>({id:d.id,name:d.name,min:d.min,due:d.due,balance:d.balance,apr:d.apr,type:d.type}))")
    out['val']['yearly'] = pg.evaluate("()=>S.yearly.map(y=>({name:y.name,amount:y.amount,month:y.month}))")
    out['val']['pagos'] = pg.evaluate("()=>paysSorted().slice(0,5).map(x=>({debt:(S.debts.find(d=>d.id===x.debt)||{}).name,date:dateWords(x.date),total:x.total}))")
    out['usadas'] = pg.evaluate("()=>__usadas()")
    out['errores_consola'] = errs
    # el borrador del presupuesto PRO (solo para leer sus números, con los mismos datos de ejemplo)
    pg.goto('file://' + os.path.abspath(args.pro)); pg.wait_for_timeout(1000)
    pg.get_by_text('Empezar con mis números', exact=True).first.click(); pg.wait_for_timeout(800)
    pro = {}
    for tab in ('El mes', 'Quincenas', '6 meses'):
        pg.get_by_role('button', name=tab, exact=True).first.click(); pg.wait_for_timeout(500)
        pro[tab] = pg.evaluate("()=>document.querySelector('#app').innerText.replace(/\\n+/g,' | ')")
    out['pro'] = pro
    # el ejemplo «justo» de la app (tight): el único que no alcanza; sirve para mostrar «No alcanza por…»
    pg.goto('file://' + os.path.abspath(args.app)); pg.wait_for_timeout(800)
    pg.evaluate("()=>{loadDemo('tight');S.lang='es';S.theme='light';S.toured=true;S.tips={money:true,savings:true,progress:true,debts:true,today:true};S.nameAsked=true;save(true);}")
    pg.reload(); pg.wait_for_timeout(900)
    pg.evaluate(JS_LIMPIAR)
    pg.evaluate("()=>{tab='savings';render();}"); pg.wait_for_timeout(1500)
    out['frag_tight'] = {k: pg.evaluate("(s)=>__limpiar(document.querySelector(s))", sel) for k, sel in (('moneyCard', '#moneyCard'), ('payOrder', '#payOrder'))}
    out['frag_tight']['tip'] = pg.evaluate("()=>{const e=document.querySelector('#mnShortTip');return e?e.textContent:''}")
    out['val_tight'] = pg.evaluate("()=>{const p=monthParts();return {left:money(freeCash()),leftN:freeCash(),inc:money(p.inc),ess:money(p.ess),debt:money(p.debt),fund:p.fund,yr:p.yr,essN:p.ess,debtN:p.debt,incN:p.inc}}")
    out['usadas'] = sorted(set(out['usadas']) | set(pg.evaluate("()=>__usadas()")))
    # el diccionario en español (v7.60) y, si se da, el de la maqueta N (lenguaje aprobado, todavía sin construir)
    dic = {'v760': pg.evaluate("()=>I18N.es")}
    if args.maqN:
        pg.goto('file://' + os.path.abspath(args.maqN)); pg.wait_for_timeout(800)
        dic['maqN'] = pg.evaluate("()=>I18N.es")
        pg.evaluate("""()=>{loadDemo('base');S.lang='es';S.theme='light';S.toured=true;S.tips={money:true,savings:true,progress:true,debts:true,today:true};S.nameAsked=true;save(true);}""")
        pg.reload(); pg.wait_for_timeout(900)
        pg.evaluate(JS_LIMPIAR)
        pg.evaluate("()=>{tab='savings';render();}"); pg.wait_for_timeout(1200)
        out['frag']['tourEnd'] = pg.evaluate("()=>__limpiar(document.querySelector('#view .e1-endrow'))")
    out['usadas'] = sorted(set(out['usadas']) | set(pg.evaluate("()=>__usadas()")))
    if args.dic:
        json.dump(dic, open(args.dic, 'w', encoding='utf-8'), ensure_ascii=False)
    b.close()

# nunca queda una línea de imagen en base64 en el archivo
txt = json.dumps(out, ensure_ascii=False, indent=1)
assert 'data:image' not in txt, 'quedó una imagen en base64 en datos-app.json'
open(args.salida, 'w', encoding='utf-8').write(txt)
print(args.salida, len(txt), 'bytes; arte usado:', out['usadas'], '; consola:', errs or 'sin errores')
