# Prueba del revisor · v7.66 «Tu mes» (e7b0af2) · los bordes armados en pantalla, a 440 × 956 (iPhone 17 Pro Max), con fotos. Solo lee la app.
# Uso: V766=/ruta/e7b0af2/app/index.html CHROME=… python3 r66_pantalla.py CARPETA_DE_FOTOS
# Cada caso parte de un estado chico y arma el borde tocando: la fila «Te llega al mes» → «Cambiar» → escribe ingreso, día de pago y aguinaldo
# → «Guardar» → «Atrás». Después lee la cajita «Por día» y su hoja (tocándola) y las compara con el modelo de aquí (el mismo de r66_dia.py):
# período = del último día de pago (incluido) al siguiente, un día que el mes no tiene pasa al último del mes; queda = round(ingreso) − round(lo básico)
# (sin deudas, sin ahorro al mes, sin gastos del año); fila del medio = piso(queda ÷ días); Por día = piso(fila ÷ 100) × 100 en colones.
# El aguinaldo: C15 en filas (A, ahorro, deuda, para vos) y C8 (no cambia «Por día» ni la hora).
import os, sys, json, math, datetime as dt
from playwright.sync_api import sync_playwright
V766 = os.environ['V766']; FOT = sys.argv[1] if len(sys.argv) > 1 else 'fotos'; os.makedirs(FOT, exist_ok=True)
R = lambda x: math.floor(x + 0.5)
sq = lambda x: ''.join((x or '').replace('›', '').split())   # textContent no pone espacio entre las partes de una cajita
def dim(y, m): return (dt.date(y + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1)).day
def mk(y, m, P):
    y, m = y + (m - 1) // 12, (m - 1) % 12 + 1
    return dt.date(y, m, min(P, dim(y, m)))
def periodo(hoy, P):
    last = mk(hoy.year, hoy.month, P)
    if last > hoy: last = mk(hoy.year, hoy.month - 1, P)
    nxt = mk(last.year, last.month + 1, P)
    return last, nxt, (nxt - last).days
BASE = {'cur': '₡', 'lang': 'es', 'salary': 650000, 'hours': 173, 'essentials': 800000.40, 'payday': 30, 'budget': 0, 'method': 'snowball', 'debts': [], 'payments': [],
        'fund': {'balance': 0, 'monthly': 0, 'log': []}, 'yearly': [], 'aguinaldo': 0, 'aguiYear': None, 'earned': []}
CARD = {'id': 'd1', 'name': 'Tarjeta BAC', 'type': 'card', 'balance': 80000.50, 'apr': 36, 'min': 15000, 'due': 5, 'ins': 0}
# (nombre, hoy, estado extra, lo que se escribe: ingreso, día, aguinaldo)
CASOS = [
    ('feb_dia27_pago31', '2027-02-27', {}, ('1,450,017.50', '31', '')),          # del 31 de enero al 28 de febrero: 28 días
    ('feb_dia28_pago31', '2027-02-28', {}, ('1,450,017.50', '31', '')),          # hoy es el día de pago (28 = el último de febrero): al 31 de marzo, 31 días
    ('bisiesto_29feb_pago30', '2028-02-29', {}, ('1,450,017.50', '30', '')),     # 29 de febrero de 2028 es el día de pago: al 30 de marzo, 30 días
    ('nov30_pago31', '2026-11-30', {}, ('903,000', '31', '')),                   # C13: la cajita dice 31; del 30 de noviembre al 31 de diciembre
    ('fin_de_anio_pago31', '2026-12-31', {}, ('903,000', '31', '')),             # del 31 de diciembre al 31 de enero
    ('quincena_pago30', '2026-10-20', {}, ('825,000.25', '30', '')),             # quincena: una sola fecha de pago (C9), la frase de sumar las dos
    ('centena_justa_3100_31d', '2026-10-20', {}, ('803,100.40', '15', '')),      # del 15 de octubre al 15 de noviembre (31 días); queda 3,100: 100 justos
    ('centena_menos_1_3099_31d', '2026-10-20', {}, ('803,099.40', '15', '')),    # queda 3,099 en 31 días: 99 → sin cajita, la de los días sola
    ('agui_0_diciembre', '2026-12-10', {'debts': [CARD]}, ('1,450,017.50', '30', '0')),          # aguinaldo 0: «—», sin filas
    ('agui_centimos_diciembre', '2026-12-10', {'debts': [CARD], 'essentials': 300000.40}, ('1,450,017.50', '30', '650,000.50')),   # C15 con céntimos
    ('agui_del_anio_pasado_y_otro', '2026-12-10', {'debts': [CARD], 'aguinaldo': 500000, 'aguiYear': 2025}, ('1,450,017.50', '30', '700,000')),   # C32: el del año pasado no cuenta; el que se escribe hoy, sí
]
SETUP = """([s])=>{Object.assign(S,{onboarded:true,toured:true,planDone:true,demo:undefined},s);S.debts=s.debts.map(d=>({...d}));S.payments=[];S.fund={...s.fund,log:[]};
  S.yearly=[];S.earned=[];S.tips={};save(true);tab='savings';render(true);return true;}"""
N = "(x)=>(x||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim()"
LEER_TU = f"""()=>{{const n={N};const d=document.querySelector('#view #mnDay'),ds=document.querySelector('#view #mnDays'),c=ds&&ds.closest('.cajitas');
  return {{dia:d?n(d.textContent):null,dias:ds?n(ds.textContent):null,uno:!!c&&c.classList.contains('uno'),free:freeCash(),dy:dayAmount(),hr:hourly(),pd:(()=>{{const p=paydays();return [p.last.getDate(),p.last.getMonth()+1,p.next.getDate(),p.next.getMonth()+1,p.days]}})()}}}}"""
LEER_HOJA = f"""()=>{{const n={N};const s=document.getElementById('sheet');return {{abierta:!!s&&s.classList.contains('open'),h3:s&&s.querySelector('h3')?n(s.querySelector('h3').textContent):null,
  filas:[...(s?s.querySelectorAll('.runway'):[])].map(r=>[n(r.children[0].textContent),n(r.children[1].textContent)]),
  caj:['ingMonth','ingPay','ingAgui'].map(i=>{{const e=document.getElementById(i);return e?n(e.textContent):null}}),texto:s?n(s.textContent):''}}}}"""
TX = """([k,o])=>t(k,o||{})"""
MON = """(xs)=>xs.map(x=>money(x))"""
out = {'casos': 0, 'ok': 0, 'mal': [], 'detalle': {}, 'errores': []}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for nom, hoy, extra, (sal, pay, agui) in CASOS:
        pg = b.new_page(viewport={'width': 440, 'height': 956}, locale='es-CR', timezone_id='America/Costa_Rica', device_scale_factor=2)
        pg.on('pageerror', lambda e: out['errores'].append([nom, str(e)])); pg.on('console', lambda m: m.type == 'error' and out['errores'].append([nom, m.text]))
        pg.clock.set_fixed_time(hoy + 'T10:00:00-06:00'); pg.goto('file://' + os.path.abspath(V766)); pg.wait_for_timeout(500)
        s = json.loads(json.dumps(BASE)); s.update(json.loads(json.dumps(extra))); pg.evaluate(SETUP, [s]); pg.wait_for_timeout(500)
        mal = []; D = {}
        antes = pg.evaluate(LEER_TU)
        # armar el borde tocando
        pg.click('#view [data-action="settings"][data-f="sSal"]'); pg.wait_for_timeout(700)
        h0 = pg.evaluate(LEER_HOJA); D['hoja_abre'] = h0['caj']
        if not (h0['abierta'] and all(h0['caj'])): mal.append(['no_abre_las_cajitas', h0])
        if s.get('aguiYear') is not None and s['aguiYear'] != int(hoy[:4]) and '—' not in (h0['caj'][2] or ''): mal.append(['C32_anio_pasado_cuenta', h0['caj'][2]])
        D['frase_quincena'] = pg.evaluate(TX, ['ing_quin', None]) in h0['texto']
        if not D['frase_quincena']: mal.append(['C9_sin_la_frase_de_quincena'])
        pg.click('#sheet [data-action=ing-edit]'); pg.wait_for_timeout(600)
        pg.fill('#sSal', sal); pg.fill('#sPay', pay)
        if agui != '': pg.fill('#sAgui', agui)
        pg.click('#sheet [data-action=ing-save]'); pg.wait_for_timeout(800)
        h1 = pg.evaluate(LEER_HOJA); D['hoja_guardada'] = h1['caj']; D['hoja_texto'] = h1['texto'][:500]
        pg.screenshot(path=os.path.join(FOT, nom + '_1_hoja_ingreso.png'))
        st = pg.evaluate("()=>({sal:S.salary,pay:S.payday,ag:S.aguinaldo,ay:S.aguiYear,ess:S.essentials})"); D['guardado'] = st
        pg.click('#sheet [data-action=sheet-back]'); pg.wait_for_timeout(800)
        if pg.evaluate("sheetOpen()"): mal.append(['atras_no_cierra'])
        r = pg.evaluate(LEER_TU); D['tu_mes'] = r
        pg.screenshot(path=os.path.join(FOT, nom + '_2_tu_mes.png'))
        # el modelo
        h = dt.date.fromisoformat(hoy); salv = float(sal.replace(',', '')); P = int(pay)
        last, nxt, days = periodo(h, P); free = R(salv) - R(s['essentials'])
        if s['debts']: free = None   # con deuda viva el pago del mes entra: aquí solo se mira C8 y C15
        if abs(st['sal'] - salv) > 1e-9 or st['pay'] != P: mal.append(['no_guardo_lo_escrito', st, salv, P])
        if r['pd'] != [last.day, last.month, nxt.day, nxt.month, days]: mal.append(['periodo', r['pd'], [last.day, last.month, nxt.day, nxt.month, days]])
        F = pg.evaluate(MON, [salv])
        if not (h1['caj'][0] or '').endswith(F[0]): mal.append(['C12_cajita_cada_mes', h1['caj'][0], F[0]])
        if not (h1['caj'][1] or '').endswith(str(P)): mal.append(['C13_cajita_dia', h1['caj'][1], P])
        if free is not None:
            fila = free // days if free > 0 else None; dy = (fila // 100) * 100 if free > 0 else 0
            D['modelo'] = {'queda': free, 'dias': days, 'fila': fila, 'por_dia': dy}
            if r['free'] != free or r['dy'] != dy: mal.append(['cuenta', r['free'], r['dy'], free, dy])
            if dy > 0:
                esp = pg.evaluate(TX, ['day_eb', None]) + ' ' + pg.evaluate(TX, ['day_about', {'amount': pg.evaluate(MON, [dy])[0]}])
                if not sq(r['dia']).startswith(sq(esp)): mal.append(['cajita_por_dia', r['dia'], esp])
                if r['uno']: mal.append(['clase_uno_con_dos_cajitas'])
                pg.click('#view #mnDay'); pg.wait_for_timeout(800)
                hp = pg.evaluate(LEER_HOJA); D['hoja_por_dia'] = hp['filas']
                pg.screenshot(path=os.path.join(FOT, nom + '_3_hoja_por_dia.png'))
                M = pg.evaluate(MON, [free, fila, dy])
                filas = [[pg.evaluate(TX, ['mn_left_eb', None]), M[0]], [pg.evaluate(TX, ['day_days', {'n': days}]), pg.evaluate(TX, ['day_per', {'amount': M[1]}])],
                         [pg.evaluate(TX, ['day_round', None]), pg.evaluate(TX, ['day_about', {'amount': M[2]}])]]
                filas = [[pg.evaluate(N, x) for x in f] for f in filas]
                if hp['filas'] != filas: mal.append(['hoja_por_dia', hp['filas'], filas])
                if not (dy * days <= free and free - dy * days <= 100 * days - 1): mal.append(['invariantes', dy, days, free])
            else:
                if r['dia'] is not None: mal.append(['C5_cajita_con_0', r['dia']])
                if not r['uno']: mal.append(['C5_dias_no_va_sola'])
        if agui != '':
            A = R(float(agui.replace(',', ''))); ok = A > 0
            if not ok:
                if '—' not in (h1['caj'][2] or ''): mal.append(['agui_0_sin_raya', h1['caj'][2]])
                if pg.evaluate(TX, ['ing_sug_you', None]) in h1['texto']: mal.append(['agui_0_con_filas'])
            else:
                if st['ay'] != h.year: mal.append(['C32_anio', st['ay']])
                e = s['essentials']; toF = R(min(max(0, 3 * e - 0), R(A * .5))); rest = A - toF
                toD = min(R(CARD['balance']), R(rest * .7)); you = rest - toD
                D['modelo_agui'] = {'A': A, 'ahorro': toF, 'deuda': toD, 'vos': you}
                M = pg.evaluate(MON, [toF, toD, you, A])
                for k, v in (('ing_sug_fund', M[0]), ('ing_sug_debt', M[1]), ('ing_sug_you', M[2])):
                    lab = pg.evaluate(TX, [k, {'name': CARD['name']}])
                    if sq(lab + v) not in sq(h1['texto']): mal.append(['C15_fila', k, lab, v])
                if toF + toD + you != A: mal.append(['C15_no_suma', toF, toD, you, A])
            # C8: el aguinaldo no cambia «Por día» ni la hora (antes = con aguinaldo 0 y el mismo ingreso)
            pg.evaluate("()=>{S.aguinaldo=0;save(true);render(true)}"); sin = pg.evaluate(LEER_TU)
            if (sin['free'], sin['dy'], sin['hr']) != (r['free'], r['dy'], r['hr']): mal.append(['C8', [sin['free'], sin['dy'], sin['hr']], [r['free'], r['dy'], r['hr']]])
        out['casos'] += 1; out['detalle'][nom] = D
        if mal: out['mal'].append([nom, mal])
        else: out['ok'] += 1
        pg.close()
    b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
