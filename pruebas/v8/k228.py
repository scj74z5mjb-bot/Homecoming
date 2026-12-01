"""K228 · spec 6v8.112 (Wil 30 nov 21:12:02Z: «quiero que se arregle antes de la beta»; tarjeta «2. Al comparar bola de nieve y avalancha,
la app solo suma intereses, no pólizas»). La comparación de los dos órdenes cuenta intereses + pólizas (simulate: interest + fees) en el
paso 4 de Armá tu plan y en la línea de Tu plan (Deudas); con eso deciden la regla de 40 horas, «da casi igual» y el monto.
Casos de Revisión (revision/2026-11-30-k192-k196-medir/INFORME.md, sección 1; corridas/polizas-real-2000.json):
  c1552 · dos préstamos con pólizas: con el total la más cara ahorra ₡608,826 (50 h): el paso 4 sugiere la más cara y Tu plan dice ₡608,826;
  c461  · «Después de Tarjeta 4 da casi igual»: con el total la diferencia es ₡30,184 (2 h): ya no sale «da casi igual» y sale ₡30,184;
  control_sin_poliza · c1552 con las pólizas en 0: igual que la regla de solo intereses (pasa antes y después);
  solo_polizas · meses e intereses redondeados iguales en los dos órdenes y pólizas distintas: la línea de Tu plan sale solo por las pólizas;
  control_igual · dos tarjetas y un préstamo con póliza que va de último en los dos órdenes: las pólizas redondean igual y todo queda como con solo intereses.
Las cifras esperadas salen de simulate() de la app (interest y fees) y de la regla del spec, no de copiar la pantalla.
Textos (Wil 21:36:46Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG1MRRvnG12hBtadWg2WcH5R, «Sí, «de intereses y pólizas»»): con pólizas que cambian entre
órdenes el paso 4 y Tu plan dicen «de intereses y pólizas» (c1552_en: «in interest and insurance»); en los dos controles no dicen «pólizas».
Uso: CHROME=… python3 v8/k228.py (APP=carpeta). K228=0 apaga el cambio (window.__v8K228 = false): tiene que fallar. Sale con 1 si algo falla.
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
APP = os.environ.get('APP') or os.path.join(AQUI, '..', '..', 'app')
D1552 = [{"id": "d0", "onb": False, "name": "Préstamo 1", "type": "loan", "balance": 7790000, "apr": 24, "min": 274668, "due": 12, "ins": 20700},
         {"id": "d1", "onb": False, "name": "Préstamo 2", "type": "loan", "balance": 6906000, "apr": 18, "min": 175411, "due": 3, "ins": 17900}]
D461 = [{"id": "d0", "onb": False, "name": "Préstamo 1", "type": "loan", "balance": 6333000, "apr": 12, "min": 179572, "due": 15, "ins": 12800},
        {"id": "d1", "onb": False, "name": "Préstamo 2", "type": "loan", "balance": 7987000, "apr": 12, "min": 162092, "due": 14, "ins": 21100},
        {"id": "d2", "onb": False, "name": "Préstamo 3", "type": "loan", "balance": 2554000, "apr": 10, "min": 122854, "due": 21, "ins": 5000},
        {"id": "d3", "onb": False, "name": "Tarjeta 4", "type": "card", "balance": 1847000, "apr": 36, "min": 55410, "due": 21, "ins": 0}]
def est(ds, b, sal):
    return {'lang': 'es', 'theme': 'light', 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True, 'salary': sal, 'hours': 173,
            'essentials': 0, 'payday': 30, 'budget': b, 'method': 'snowball', 'planDone': True, 'debts': ds,
            'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'aguinaldo': 0, 'payments': [], 'toured': True,
            'tips': {'today': True, 'debts': True, 'money': True, 'progress': True}}
def sin_poliza(ds): return [dict(d, ins=0) for d in ds]
CASOS = {
    'c1552': (est(D1552, 495087, 2105000), 'total'),
    'c461': (est(D461, 619928, 2092000), 'total'),
    'c1552_en': (dict(est(D1552, 495087, 2105000), lang='en'), 'total'),
    'control_sin_poliza': (est(sin_poliza(D1552), 495087, 2105000), 'interes'),
    'control_igual': (est([{"id": "a", "onb": False, "name": "Tarjeta A", "type": "card", "balance": 900000, "apr": 48, "min": 36000, "due": 5, "ins": 0},
                           {"id": "b", "onb": False, "name": "Tarjeta B", "type": "card", "balance": 400000, "apr": 24, "min": 16000, "due": 9, "ins": 0},
                           {"id": "c", "onb": False, "name": "Préstamo C", "type": "loan", "balance": 3000000, "apr": 12, "min": 110000, "due": 20, "ins": 9000}],
                          262000, 1200000), 'igual'),
    # pólizas con céntimos que difieren entre órdenes pero redondean igual (₡1.82 y ₡2.24): punto 3, todo como hoy (₡262,054, no ₡262,055).
    # Lo halló el revisor de Revisión 2 (K228, 30 nov): la cuenta sumaba esos céntimos aunque redondearan igual.
    'control_centimos': (est([{"id": "d0", "onb": False, "name": "Préstamo 1", "type": "loan", "balance": 2353563, "apr": 45, "min": 115356, "due": 5, "ins": 0.14},
                              {"id": "d1", "onb": False, "name": "Tarjeta 2", "type": "card", "balance": 1688939, "apr": 15, "min": 101749, "due": 6, "ins": 0}],
                             339181, 1500000), 'igual'),
    # solo las pólizas cambian entre órdenes (Revisión 2 y 3, 1 dic 00:39Z: el hueco de Tu plan): los dos órdenes terminan en 5 meses con
    # ₡2,977 de intereses redondeados, y las pólizas dan ₡34,000 (más cara primero) y ₡26,000 (más pequeña primero). Sin K228 Tu plan no
    # dice nada (two sale de meses e intereses); con K228 dice ₡8,000 «de intereses y pólizas». Estado hallado con simulate() de la app.
    'solo_polizas': (est([{"id": "a", "onb": False, "name": "Préstamo A", "type": "loan", "balance": 100000, "apr": 0, "min": 55000, "due": 5, "ins": 8000},
                          {"id": "b", "onb": False, "name": "Préstamo B", "type": "loan", "balance": 370000, "apr": 3, "min": 45000, "due": 9, "ins": 2000}],
                         110000, 600000), 'total'),
}
# lee la app: el paso 4 (sugerencia y frase) y la línea de Tu plan; y las cuentas de simulate para lo esperado
JS = """(e)=>{try{closeSheet(true)}catch(_){}S=e;save(true);wiz=null;wizOpen();wiz.step=4;render(true);
 const W=wizAll(),b=wiz.budget,A=simulate(W,b,'avalanche'),Sn=simulate(W,b,'snowball');
 const q=s=>document.querySelector(s),sec=q('.wz-sug'),why=(q('.wz-why')||{}).textContent||'';
 const r={b,okA:A.ok,okS:Sn.ok,mA:A.months,mS:Sn.months,iA:A.interest,iS:Sn.interest,fA:A.fees,fS:Sn.fees,hourly:hourly(),sug:sec?sec.dataset.sug:null,why};
 wiz=null;tab='debts';render(true);const pc=q('#planCard');r.plan=pc?[...pc.querySelectorAll('p.hint')].map(p=>p.textContent).join(' | '):null;return r;}"""
def money(x): return '₡' + format(round(x), ',')
async def main():
    fallas, n = [], 0
    def ok(c, m):
        nonlocal n; n += 1
        if not c: fallas.append(m)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
        ctx = await b.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', reduced_motion='reduce')
        if os.environ.get('K228') == '0': await ctx.add_init_script('window.__v8K228 = false')
        pg = await ctx.new_page(); errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.clock.set_fixed_time('2026-11-15T10:00:00-06:00')
        await pg.goto('file://' + os.path.abspath(os.path.join(APP, 'index.html'))); await pg.wait_for_timeout(1500)
        for k, (e, modo) in CASOS.items():
            r = await pg.evaluate(JS, e)
            ok(r['okA'] and r['okS'], f'{k}: los dos órdenes tienen plan')
            dI = r['iS'] - r['iA']; dF = r['fS'] - r['fA']; dT = dI + dF
            if k == 'solo_polizas': ok(r['mA'] == r['mS'] and round(r['iA']) == round(r['iS']) and round(r['fA']) != round(r['fS']), f'{k}: control, mismos meses e intereses redondeados y pólizas distintas ({r["mA"]}/{r["mS"]}, {r["iA"]}/{r["iS"]}, {r["fA"]}/{r["fS"]})')
            if modo == 'igual': ok(round(r['fS']) == round(r['fA']), f'{k}: control, pólizas iguales en los dos órdenes ({r["fA"]}, {r["fS"]})')
            if modo == 'interes': ok(r['fS'] == 0 and r['fA'] == 0, f'{k}: control, sin pólizas')
            d = dT if modo == 'total' else dI
            dh = round(d / r['hourly'])
            sug = 'avalanche' if dh >= 40 else 'snowball'
            ok(r['sug'] == sug, f'{k}: el paso 4 sugiere {r["sug"]}, la regla con {"intereses + pólizas" if modo == "total" else "intereses"} da {sug} (dif {money(d)}, {dh} h)')
            tiny = abs(dh) < 1
            ok(('da casi igual' in r['why'].lower()) == tiny, f'{k}: «da casi igual» {"debería" if tiny else "no debería"} salir: «{r["why"]}»')
            if not tiny: ok(money(abs(d)) in r['why'], f'{k}: el paso 4 dice {money(abs(d))}: «{r["why"]}»')
            if abs(dh) >= 1: ok(r['plan'] is not None and money(abs(d)) in r['plan'], f'{k}: Tu plan dice {money(abs(d))}: «{r["plan"]}»')
            else: ok(r['plan'] is not None and '₡' not in r['plan'], f'{k}: Tu plan sin monto (casi lo mismo): «{r["plan"]}»')
            en = e.get('lang') == 'en'; pal = 'in interest and insurance' if en else 'intereses y pólizas'; pol = 'insurance' if en else 'pólizas'
            if modo == 'total':
                if not tiny: ok(pal in r['why'], f'{k}: el paso 4 dice «{pal}»: «{r["why"]}»')
                # Revisión 3, 1 dic (K244): el monto y «{pal}» en el mismo renglón de Tu plan, así otra cifra igual en otro renglón no basta
                ok(any(pal in s and (abs(dh) < 1 or money(abs(d)) in s) for s in (r['plan'] or '').split(' | ')), f'{k}: Tu plan dice «{pal}»{"" if abs(dh) < 1 else " con " + money(abs(d)) + " en el mismo renglón"}: «{r["plan"]}»')
            else:
                ok(pol not in r['why'] and pol not in (r['plan'] or ''), f'{k}: control, sin «{pol}» en el paso 4 ni en Tu plan')
            print(k, json.dumps({'dif_intereses': round(dI), 'dif_polizas': round(dF), 'horas': dh, 'sug': r['sug'], 'why': r['why'], 'plan': r['plan']}, ensure_ascii=False))
        ok(not errs, f'consola: {errs[:2]}')
        await b.close()
    print(f'K228: {n - len(fallas)} de {n} comprobaciones pasan')
    for f in fallas: print(' - ' + f)
    sys.exit(1 if fallas else 0)
asyncio.run(main())
