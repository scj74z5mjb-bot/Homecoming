# Prueba del revisor · v7.66 «Tu mes» (e7b0af2) · 6o.3 las horas (U6, C26, C27, C30, C31), contra un modelo escrito aquí desde el spec. Solo lee la app.
# Uso: V766=… CHROME=… python3 r66_horas.py [BIENVENIDAS [SEMILLA]]
#  A. La bienvenida tocando la pantalla, al azar: tarjeta (20/40/48/60), «Otro número» con textos raros o «No sé». Modelo: h = round(lo escrito);
#     válido de 1 a 112; S.hours = round(h × 52 ÷ 12); «No sé» = 40 → 173; revelación = round(deuda ÷ (ingreso ÷ S.hours)); la cajita de Hoy, igual.
#     El aviso «por hora» (menos de ₡500 la hora) sale una vez antes de la revelación.
#  B. Ajustes: lo que muestra la fila (round(S.hours × 12 ÷ 52), «—» si S.hours no es un número > 0) y lo que guarda cada texto.
#  C. Las horas con S.hours ≠ 173: la cajita de Hoy y las horas en casa; «—» sin salario o sin horas (C30).
import os, sys, json, math, random
from playwright.sync_api import sync_playwright
V766 = os.environ['V766']; NB = int(sys.argv[1]) if len(sys.argv) > 1 else 40; random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 7663)
R = lambda x: math.floor(x + 0.5)
LEIDO = {'1': 1, '37,5': 37.5, '37.5': 37.5, '112': 112, '113': 113, '0': 0, 'abc': 0, '-5': 5, '40 horas': 40, '0,4': 0.4, '112,4': 112.4, '112,5': 112.5,
         '0,5': 0.5, '1,49': 1.49, '': 0, '54': 54, '7': 7, '99,5': 99.5, '45': 45}   # lo que lee num() (6l M; U6 «Cálculo» 1), escrito a mano
def horas_mes(h): return R(h * 52 / 12)
out = {'A': {'n': 0, 'ok': 0, 'mal': [], 'cuentas': {}}, 'B': {'n': 0, 'ok': 0, 'mal': []}, 'C': {'n': 0, 'ok': 0, 'mal': []}, 'ida_y_vuelta_1_112': None, 'errores': []}
def cuenta(k): out['A']['cuentas'][k] = out['A']['cuentas'].get(k, 0) + 1
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    # A · la bienvenida
    for i in range(NB):
        ctx = b.new_context(viewport={'width': 440, 'height': 956}, locale='es-CR', timezone_id='America/Costa_Rica'); pg = ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
        pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(V766)); pg.wait_for_timeout(500)
        debt = random.choice([1000000, 250000, 4800000, 75000.5]); sal = random.choice([650000, 452317.48, 1200000, 40000, 25000]); pay = random.choice([20000, 15000])
        modo = random.choice(['tarjeta', 'tarjeta', 'otro', 'otro', 'otro', 'nose'])
        val = random.choice([20, 40, 48, 60]) if modo == 'tarjeta' else random.choice(list(LEIDO)) if modo == 'otro' else None
        mal = []; out['A']['n'] += 1
        try:
            pg.click('[data-action="onb-next"]'); pg.wait_for_timeout(450)
            if pg.locator('#onbName').count(): pg.fill('#onbName', 'Ana'); pg.click('[data-action="onb-next"]'); pg.wait_for_timeout(450)
            for x in (debt, pay, sal):
                pg.fill('#onbIn', str(x)); pg.click('[data-action="onb-next"]'); pg.wait_for_timeout(450)
            paso5 = pg.evaluate("()=>onbStep")
            if paso5 != 5: mal.append(['no_llega_al_paso_5', paso5])
            if modo == 'tarjeta': pg.click(f'[data-action="onb-hw"][data-h="{val}"]'); pg.wait_for_timeout(200); pg.click('[data-action="onb-next"]')
            elif modo == 'otro': pg.click('[data-action="onb-hw-other"]'); pg.wait_for_timeout(250); pg.fill('#onbIn', val); pg.click('[data-action="onb-next"]')
            else: pg.click('[data-action="onb-h-skip"]')
            pg.wait_for_timeout(450)
            x = val if modo == 'tarjeta' else (LEIDO[val] if modo == 'otro' else 40); h = R(x); valido = 1 <= h <= 112
            st = pg.evaluate("()=>({s:onbStep,err:(document.querySelector('#onbErr')||{}).textContent||'',T:{herr:t('ob_h_err')}})")
            if not valido:
                cuenta('otro_no_valido')
                if st['s'] != 5 or st['err'] != st['T']['herr']: mal.append(['no_valido_avanza_o_sin_error', val, st])
            else:
                hm = horas_mes(h); hr = sal / hm; bajo = hr < 500
                if bajo:
                    cuenta('aviso_por_hora')
                    esp = pg.evaluate("([hr])=>t('ob_warn_low',{hourly:money(hr)})", [hr])
                    if st['s'] != 5 or st['err'] != esp: mal.append(['aviso_por_hora', st, esp])
                    if modo == 'nose': pg.click('[data-action="onb-h-skip"]')
                    else: pg.click('[data-action="onb-next"]')
                    pg.wait_for_timeout(450); st = pg.evaluate("()=>({s:onbStep})")
                if st['s'] != 6: mal.append(['no_llega_a_la_revelacion', val, st])
                else:
                    rv = pg.evaluate("()=>{const r=document.querySelector('#revealNum');return r?+r.dataset.roll:null}")
                    esp = R(debt / (sal / hm))
                    if rv != esp: mal.append(['revelacion', val, rv, esp])
                    pg.click('[data-action="onb-finish"]'); pg.wait_for_timeout(700)
                    fin = pg.evaluate("()=>{tab='today';render(true);const c=document.querySelector('#hoursCard [data-roll]');return {hours:S.hours,hoy:c?+c.dataset.roll:null,hoytxt:(document.querySelector('#hoursCard .num')||{}).textContent}}")
                    if fin['hours'] != hm: mal.append(['S.hours', val, fin['hours'], hm])
                    if fin['hoy'] != esp: mal.append(['hoy_igual_revelacion', fin, esp])
                    cuenta(modo + ('_' + str(val) if modo != 'nose' else ''))
        except Exception as ex:
            mal.append(['excepcion', str(ex)[:200]])
        if errs: mal.append(['errores', errs[:3]])
        if mal: out['A']['mal'].append([i, modo, val, debt, sal, mal])
        else: out['A']['ok'] += 1
        ctx.close()
    # B y C · Ajustes y Hoy, en una sola página
    pg = b.new_page(viewport={'width': 440, 'height': 956}, locale='es-CR', timezone_id='America/Costa_Rica')
    pg.on('pageerror', lambda e: out['errores'].append(str(e))); pg.on('console', lambda m: m.type == 'error' and out['errores'].append(m.text))
    pg.clock.set_fixed_time('2026-10-20T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(V766)); pg.wait_for_timeout(400)
    BASE = """([h,sal])=>{Object.assign(S,{lang:'es',cur:'₡',onboarded:true,toured:true,planDone:true,demo:undefined,yearly:[],aguinaldo:0,method:'snowball',payday:30,salary:sal,essentials:300000,budget:20000,
      debts:[{id:'d0',name:'Tarjeta',type:'card',balance:1000000,apr:0,min:20000,due:10,ins:0},{id:'d1',name:'Moto',type:'loan',balance:333333.33,apr:0,min:20000,due:12,ins:0}],
      payments:[{id:'p0',debt:'d0',date:'2026-09-05',total:123456.78,interest:0,ins:0}],fund:{balance:0,monthly:0,log:[]},earned:[]});if(h===undefined)delete S.hours;else S.hours=h;save(true);tab='today';render(true);return true;}"""
    MIRA = """()=>{const c=document.querySelector('#hoursCard'),r=c&&c.querySelector('[data-roll]');return {fila:setVal('hrs'),hoy:r?+r.dataset.roll:null,hoytxt:c?(c.querySelector('.num')||{}).textContent:null,hf:hoursFloor(),hourly:hourly()}}"""
    VALS = [173, 208, 260, 170, 485, 4, 1000, 2, 87, 39.5, 0, -1, None, float('nan'), 1e9]   # un texto («40») no entra: okShared pide número
    for hv in VALS:
        for sal in (650000, 0):
            pg.evaluate(BASE, [hv if not (isinstance(hv, float) and math.isnan(hv)) else None, sal])
            if isinstance(hv, float) and math.isnan(hv): pg.evaluate("()=>{S.hours=NaN;render(true);}")
            r = pg.evaluate(MIRA); out['C']['n'] += 1; mal = []
            num_ok = isinstance(hv, (int, float)) and not (isinstance(hv, float) and math.isnan(hv)) and hv > 0
            fila = str(R(hv * 12 / 52)) if num_ok else '—'
            if r['fila'] != fila: mal.append(['fila_ajustes', r['fila'], fila])
            hourly = (sal / hv) if (num_ok and sal > 0) else 0
            if hourly > 0:
                esp = R((1000000 + 333333.33) / hourly); hf = math.floor(123456.78 / hourly + 1e-9)
                if r['hoy'] != esp or r['hf'] != hf: mal.append(['hoy_horas', r['hoy'], esp, r['hf'], hf])
            elif (r['hoytxt'] or '').strip() != '—': mal.append(['C30_sin_raya', r['hoytxt']])
            if mal: out['C']['mal'].append([hv if not (isinstance(hv, float) and math.isnan(hv)) else 'NaN', sal, mal])
            else: out['C']['ok'] += 1
    ENTRADAS = list(LEIDO) + ['40', '48', '60', '20', '112,49', '0,49']
    LEIDO.update({'40': 40, '48': 48, '60': 60, '20': 20, '112,49': 112.49, '0,49': 0.49})
    for ent in ENTRADAS:
        for antes in (173, 170, 260):
            pg.evaluate(BASE, [antes, 650000]); pg.evaluate("()=>{shSetField('hrs');}"); pg.wait_for_timeout(350)
            pg.fill('#sHrs', ent); pg.click('[data-action="set-save"][data-k="hrs"]'); pg.wait_for_timeout(700)
            r = pg.evaluate("()=>({hours:S.hours,abierta:sheetOpen()})"); out['B']['n'] += 1
            x = LEIDO[ent]
            esp_h, esp_ab = (173, False) if not (x > 0) else ((horas_mes(R(x)), False) if 1 <= R(x) <= 112 else (antes, True))
            if r['hours'] != esp_h or r['abierta'] != esp_ab: out['B']['mal'].append([ent, antes, r, esp_h, esp_ab])
            else: out['B']['ok'] += 1
            pg.evaluate("()=>{if(sheetOpen())closeSheet(true);}"); pg.wait_for_timeout(200)
    for antes in (170, 173, 1000, 2):   # guardar sin tocar no cambia S.hours
        pg.evaluate(BASE, [antes, 650000]); pg.evaluate("()=>{shSetField('hrs');}"); pg.wait_for_timeout(350); pg.click('[data-action="set-save"][data-k="hrs"]'); pg.wait_for_timeout(300)
        r = pg.evaluate("()=>S.hours"); out['B']['n'] += 1
        if r != antes: out['B']['mal'].append(['sin_tocar', antes, r])
        else: out['B']['ok'] += 1
    out['ida_y_vuelta_1_112'] = all(R(horas_mes(h) * 12 / 52) == h for h in range(1, 113))
    b.close()
for k in ('A', 'B', 'C'): out[k]['mal'] = out[k]['mal'][:20]
print(json.dumps(out, ensure_ascii=False, indent=1))
