"""v792/aj.py · prueba independiente de la v7.92 (spec «## 6aj, v7.92», 6aj.1 a 6aj.4).

Regla 12: la escribió un agente que NO construyó la v7.92, desde el texto de 6aj.4 (y 6aj.1 a 6aj.3) y el diagnóstico K016, K013 y P064
(tablero-2026-11-01/filas.md). Los textos nuevos van escritos aquí, copiados del spec (sin etiquetas para la línea de Deudas): no se toman de la app.
De la app solo se usa para LLEGAR y LEER lo que ya existía en la v7.91: el estado en localStorage, sample(), las pestañas `.tabs [data-tab]`,
la fila del ahorro de «Tu mes» (`#payOrder [data-tab=progress][data-scroll=fundProg]`), la cajita de Hoy (`#fundMini`), `[data-step=under]`,
S, I18N (solo para el nombre de la fila «Tus deudas»), tab, history y simulate()/monthCost() para los controles.

Casos (SOLO=k016,libre,atras elige):
  k016   6aj.1: pago igual a los intereses (al colón): Deudas (plan_eq / plan_eq_ins) y Hoy (st_eq_t / st_eq_b), ES y EN; ₡19,999 sigue «crece»; ₡20,001 sin aviso;
         préstamo con póliza igual; los redondeos del spec (₡20,000.40 igual; ₡20,000.50 no). 320, 390 y 440, día y noche, sin desbordes.
  libre  6aj.2: todas las deudas en ₡0 con pago ₡520,000: la línea de «Tu mes», sin fila «Tus deudas», «Lo que te queda» igual que en la v7.91 (₡561,292);
         sin deudas anotadas, o con pago de menos de ₡1, no sale. ES y EN, 320/390/440, día y noche.
  atras  6aj.3: Tu plata → fila del ahorro → Progreso → Atrás: Tu plata a la misma altura; otro Atrás: Hoy; con la pestaña de abajo, Atrás: Hoy;
         recargar en Progreso: Hoy; un solo paso; pestaña de abajo y logo borran lo recordado. 320/390/440, día y noche.

Cada caso imprime un JSON con ok_* (lo nuevo: falla con la v7.91) y ok_control_* (pasan con las dos versiones). Termina con assert.
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v792/aj.py [carpeta de la app]   (por defecto ../app)
      Las medidas se corren también con FONTCONFIG_FILE=$PWD/letra-angosta.conf.
"""
import asyncio, json, math, os, re, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v790'))
from _v790 import (abrir, est, esperar, cerrar_recorrido, deuda, ok, resultado, es_control, async_playwright,  # noqa: E402
                   CHROME, SOLO, FUENTE, LETRA, BASE, KEY_POR_DEFECTO)

RELOJ = '2026-10-21T10:00:00-06:00'   # el reloj de los scripts del diagnóstico (k016.py, k013.py, p064.py)
ANCHOS = [(320, 568), (390, 844), (440, 956)]
TEMAS = ['light', 'dark']

# ---------------------------------------------------------------- lo que dice el spec, escrito a mano (6aj.1 y 6aj.2)
def sin_etiquetas(s):
    return re.sub(r'<[^>]+>', '', s)


PLAN_EQ = {   # 6aj.1.4, tal cual, con {pay} y {interest}
    'es': {'plan_eq': 'Con <strong>{pay}</strong> al mes, los intereses (unos <strong>{interest}</strong>) se comen todo tu pago: <span class=warn>así la deuda no baja.</span> Subir el pago o hablar con el banco cambia eso.',
           'plan_eq_ins': 'Con <strong>{pay}</strong> al mes, los intereses y las pólizas (unos <strong>{interest}</strong>) se comen todo tu pago: <span class=warn>así la deuda no baja.</span> Subir el pago o hablar con el banco cambia eso.',
           'warn': 'así la deuda no baja.', 'st_t': 'Tu pago solo cubre los intereses', 'st_b': 'Así la deuda no baja. Mirá tu plan.'},
    'en': {'plan_eq': 'With <strong>{pay}</strong> a month, the interest (about <strong>{interest}</strong>) takes all of your payment: <span class=warn>this way the debt does not go down.</span> Paying more or talking to the bank changes that.',
           'plan_eq_ins': 'With <strong>{pay}</strong> a month, the interest and insurance (about <strong>{interest}</strong>) take all of your payment: <span class=warn>this way the debt does not go down.</span> Paying more or talking to the bank changes that.',
           'warn': 'this way the debt does not go down.', 'st_t': 'Your payment only covers the interest', 'st_b': 'This way the debt does not go down. See your plan.'},
}
# lo que la v7.91 ya decía y sigue diciendo con el pago menor (v7.91, I18N plan_under / st_under_*), para los controles
PLAN_UNDER = {
    'es': {'plan_under': 'Con <strong>{pay}</strong> al mes, los intereses (unos <strong>{interest}</strong>) son más que tu pago: <span class=warn>así la deuda crece.</span> Subir el pago o hablar con el banco cambia eso.',
           'plan_under_ins': 'Con <strong>{pay}</strong> al mes, los intereses y las pólizas (unos <strong>{interest}</strong>) son más que tu pago: <span class=warn>así la deuda crece.</span> Subir el pago o hablar con el banco cambia eso.',
           'st_t': 'Tu pago no cubre los intereses', 'st_b': 'Así la deuda crece. Mirá tu plan.'},
    'en': {'plan_under': 'With <strong>{pay}</strong> a month, the interest (about <strong>{interest}</strong>) is more than your payment: <span class=warn>this way the debt grows.</span> Paying more or talking to the bank changes that.',
           'plan_under_ins': 'With <strong>{pay}</strong> a month, the interest and insurance (about <strong>{interest}</strong>) are more than your payment: <span class=warn>this way the debt grows.</span> Paying more or talking to the bank changes that.',
           'st_t': 'Your payment does not cover the interest', 'st_b': 'This way the debt grows. See your plan.'},
}
MN_FREE = {'es': 'Ya no tenés deudas: te quedan {amount} más cada mes. Te sugiero apartar una parte.',   # 6aj.2.3
           'en': 'You have no debts left: you have {amount} more each month. I suggest setting part of it aside.'}


def texto_plan(tabla, clave, lang, pay, interest):
    return sin_etiquetas(tabla[lang][clave].replace('{pay}', pay).replace('{interest}', interest))


def n(s):
    """El texto como se lee: espacios duros y dobles como un espacio."""
    return re.sub(r'\s+', ' ', (s or '').replace(' ', ' ').replace(' ', ' ')).strip()


# ---------------------------------------------------------------- estados
def est_deuda(lang, tema, debts, budget, **k):
    e = est(lang=lang)
    e['debts'] = debts
    e['budget'] = budget
    e['theme'] = tema
    e.update(k)
    return e


def tarjeta(balance=1000000, minimo=20000, apr=24):
    return deuda('d1', 'Tarjeta', 'card', balance, minimo, 20, apr=apr)


def prestamo_poliza(balance=1000000, minimo=25000, apr=24, ins=5000):
    return deuda('d1', 'Préstamo', 'loan', balance, minimo, 20, apr=apr, ins=ins)


async def contexto(b, W, H, e, tema, lang):
    return await abrir(b, W=W, H=H, est_=e, tema=tema, lang=lang, reloj=RELOJ)


async def ir_tab(pg, t_):
    await pg.click(f'.tabs [data-tab={t_}]'); await esperar(pg, 550)


DESBORDE = """()=>{const de=document.documentElement,W=de.clientWidth;return {sw:de.scrollWidth,cw:W,bodyW:document.body.scrollWidth}}"""

AVISO_DEUDAS = """()=>{const out=[];for(const w of document.querySelectorAll('#view .warn')){const p=w.parentElement;
  const t=(p.innerText||'');if(!/(intereses|interest)/i.test(t)||!/(tu pago|your payment)/i.test(t))continue;
  const r=p.getBoundingClientRect(),W=document.documentElement.clientWidth;
  out.push({texto:t,warn:w.innerText,html:p.innerHTML,strongs:[...p.querySelectorAll('strong')].map(s=>s.innerText),izq:r.left,der:r.right,W,
            corta:p.scrollWidth>p.clientWidth+1})}
  return {n:out.length,primero:out[0]||null,vista:document.getElementById('view').innerText}}"""

PASO_HOY = """()=>{const s=document.querySelector('#view [data-step=under]');if(!s)return {hay:false,pasos:[...document.querySelectorAll('#view [data-step]')].map(x=>x.dataset.step)};
  const b=s.querySelector('button.step')||s,c=b.querySelector('.c'),st=c?c.querySelector('strong'):null,r=b.getBoundingClientRect(),W=document.documentElement.clientWidth;
  return {hay:true,titulo:st?st.innerText:'',cuerpo:c&&st?c.innerText.replace(st.innerText,'').trim():'',action:b.getAttribute('data-action'),tab:b.getAttribute('data-tab'),
          izq:r.left,der:r.right,W}}"""


# ================================================================ k016
CASOS_K016 = [   # (clave, deuda, pago, esperado)  esperado: 'eq' | 'eq_ins' | 'crece' | 'crece_ins' | 'nada'
    ('igual', lambda: [tarjeta()], 20000, 'eq'),
    ('menos_1', lambda: [tarjeta(minimo=19999)], 19999, 'crece'),
    ('mas_1', lambda: [tarjeta()], 20001, 'nada'),
    ('poliza_igual', lambda: [prestamo_poliza()], 25000, 'eq_ins'),
    ('redondeo_igual', lambda: [tarjeta(balance=1000020)], 20000, 'eq'),           # intereses ₡20,000.40, pago ₡20,000 (el ejemplo de 6aj.1.2)
    ('redondeo_menor', lambda: [tarjeta(balance=1000025)], 20000, 'crece'),        # intereses ₡20,000.50 se ven ₡20,001: el pago de ₡20,000 es menor
    ('poliza_menos_1', lambda: [prestamo_poliza(minimo=24999)], 24999, 'crece_ins'),
]


async def leer_k016(b, W, H, tema, lang, clave, debts, pago, esperado, R, pref):
    ctx, pg, errs = await contexto(b, W, H, est_deuda(lang, tema, debts(), pago), tema, lang)
    try:
        sim = await pg.evaluate("()=>{const s=simulate(S.debts.map(d=>({...d})),S.budget,S.method);return {ok:s.ok,cost:monthCost(),budget:S.budget}}")
        await ir_tab(pg, 'debts')
        d = await pg.evaluate(AVISO_DEUDAS)
        dz = await pg.evaluate(DESBORDE)
        await ir_tab(pg, 'today')
        h = await pg.evaluate(PASO_HOY)
        hz = await pg.evaluate(DESBORDE)
        # el paso abre lo mismo que antes: Deudas
        abre = None
        if h.get('hay'):
            await pg.click('#view [data-step=under] button.step'); await esperar(pg, 550)
            abre = await pg.evaluate("()=>tab")
        R[f'errores_{pref}'] = errs
    finally:
        await ctx.close()
    pay, inter = money_es(sim['budget']), money_es(sim['cost'])
    info = {'sim': sim, 'deudas': (d['primero'] or {}).get('texto'), 'hoy': [h.get('titulo'), h.get('cuerpo')]}
    # ---- controles: el montaje es el que el diagnóstico midió (el pago no alcanza o apenas alcanza, simulate no termina)
    if esperado == 'nada':
        ok(R, f'control_{pref}_simulate_termina', sim['ok'] is True, info)
        ok(R, f'control_{pref}_pago_mayor_que_los_intereses', sim['budget'] > sim['cost'], info)
    else:
        ok(R, f'control_{pref}_simulate_no_termina', sim['ok'] is False, info)
        ok(R, f'control_{pref}_pago_no_mayor_que_los_intereses', round(sim['budget']) <= round(sim['cost']) or sim['budget'] <= sim['cost'], info)
    ok(R, f'control_{pref}_sin_desborde', dz['sw'] <= dz['cw'] and hz['sw'] <= hz['cw'], [dz, hz])
    ok(R, f'control_{pref}_paso_dentro_de_pantalla', (not h.get('hay')) or (h['izq'] >= 0 and h['der'] <= h['W'] + .5), h)
    if esperado in ('eq', 'eq_ins'):
        clave_t = 'plan_eq' + ('_ins' if esperado == 'eq_ins' else '')
        esp = texto_plan(PLAN_EQ, clave_t, lang, pay, inter)
        p = d['primero']
        ok(R, f'{pref}_deudas_texto_exacto', bool(p) and n(p['texto']) == esp, [n(p['texto']) if p else None, esp])
        ok(R, f'{pref}_deudas_warn', bool(p) and n(p['warn']) == PLAN_EQ[lang]['warn'], p and p['warn'])
        ok(R, f'{pref}_deudas_dos_montos_en_negrita', bool(p) and p['strongs'] == [pay, inter], p and p['strongs'])
        ok(R, f'{pref}_deudas_una_sola_frase', d['n'] == 1, d['n'])
        ok(R, f'{pref}_hoy_titulo', h.get('hay') and n(h['titulo']) == PLAN_EQ[lang]['st_t'], [h.get('titulo'), PLAN_EQ[lang]['st_t']])
        ok(R, f'{pref}_hoy_texto', h.get('hay') and n(h['cuerpo']) == PLAN_EQ[lang]['st_b'], [h.get('cuerpo'), PLAN_EQ[lang]['st_b']])
        ok(R, f'control_{pref}_hoy_abre_deudas', abre == 'debts', abre)
        if p:
            ok(R, f'{pref}_deudas_dentro_de_pantalla', p['izq'] >= 0 and p['der'] <= p['W'] + .5 and not p['corta'], p)
    elif esperado in ('crece', 'crece_ins'):
        clave_t = 'plan_under' + ('_ins' if esperado == 'crece_ins' else '')
        esp = texto_plan(PLAN_UNDER, clave_t, lang, pay, inter)
        p = d['primero']
        ok(R, f'control_{pref}_deudas_sigue_crece', bool(p) and n(p['texto']) == esp, [n(p['texto']) if p else None, esp])
        ok(R, f'control_{pref}_hoy_sigue_crece', h.get('hay') and n(h['titulo']) == PLAN_UNDER[lang]['st_t'] and n(h['cuerpo']) == PLAN_UNDER[lang]['st_b'], h)
        # y no dice «no baja» (6aj.1.3)
        ok(R, f'{pref}_no_dice_no_baja', 'no baja' not in d['vista'] and 'does not go down' not in d['vista'] and 'no baja' not in ((h.get('titulo') or '') + (h.get('cuerpo') or '')), None)
    else:
        malo = re.search(r'así la deuda (crece|no baja)|this way the debt (grows|does not go down)', d['vista'])
        ok(R, f'{pref}_deudas_sin_aviso', d['n'] == 0 and not malo, [d['n'], malo and malo.group(0)])
        ok(R, f'{pref}_hoy_sin_paso', not h.get('hay'), h)
    R.setdefault('info_' + pref, info)


def money_es(x):
    """Cómo se ve un monto en colones (money(): al colón, coma de miles). Escrito aquí; los montos de los casos son enteros o con céntimos."""
    return '₡' + format(int(math.floor(x + .5)), ',')


async def c_k016(b):
    R = {}
    # la matriz completa con el caso del spec (igual) y con póliza: 320/390/440, día y noche, ES y EN
    for (W, H) in ANCHOS:
        for tema in TEMAS:
            for lang in ('es', 'en'):
                for clave, debts, pago, esperado in CASOS_K016:
                    completo = clave in ('igual', 'poliza_igual')
                    if not completo and not (W == 390 and tema == 'light'):
                        continue
                    pref = f'{clave}_{lang}_{W}_{"n" if tema == "dark" else "d"}'
                    await leer_k016(b, W, H, tema, lang, clave, debts, pago, esperado, R, pref)
    return R


# ================================================================ libre
MUESTRA_JS = """([mods,tema,lang])=>{const s=sample();s.onboarded=true;s.toured=true;s.tips={today:1,debts:1,savings:1,progress:1,money:1};s.theme=tema;s.lang=lang;
  s.name='';s.nameAsked=true;(new Function('s',mods))(s);return JSON.stringify(s)}"""

TU_MES = """()=>{const o=document.getElementById('payOrder');if(!o)return {hay:false};
  const hijos=[...o.children].map(x=>({tag:x.tagName,txt:(x.innerText||'').replace(/\\s+/g,' ').trim().slice(0,160),boton:x.tagName==='BUTTON'||!!x.closest('button,[data-action],a'),da:x.getAttribute('data-action')}));
  const W=document.documentElement.clientWidth,cr=o.getBoundingClientRect();
  const filas=[...o.querySelectorAll('.row-btn')].map(x=>(x.querySelector('.name')||x).innerText.replace(/\\s+/g,' ').trim());
  const tot=o.querySelector('#mnTot .amt');
  // la línea: el elemento de texto más pequeño que contiene un fragmento de la frase
  const lin=[...o.querySelectorAll('*')].filter(x=>/(Ya no ten[eé]s deudas|You have no debts left)/.test(x.innerText||'')).sort((a,b)=>a.innerText.length-b.innerText.length)[0]||null;
  let L=null;if(lin){const r=lin.getBoundingClientRect(),cs=getComputedStyle(lin);L={texto:lin.innerText,tag:lin.tagName,boton:!!lin.closest('button,[data-action],a'),cursor:cs.cursor,tabindex:lin.getAttribute('tabindex'),role:lin.getAttribute('role'),
    izq:r.left,der:r.right,alto:r.height,corta:lin.scrollWidth>lin.clientWidth+1,dentro:r.left>=cr.left-.5&&r.right<=cr.right+.5,
    // el lugar: cuántos hijos de #payOrder hay antes de la línea y qué filas (por nombre) caen antes y después
    indice:[...o.children].findIndex(c=>c===lin||c.contains(lin)),color:cs.color,tam:cs.fontSize}}
  const de=document.documentElement;
  return {hay:true,hijos,filas,total:tot?tot.innerText.replace(/\\s+/g,' ').trim():null,linea:L,sw:de.scrollWidth,cw:de.clientWidth,W}}"""


def digitos(s):
    m = re.sub(r'[^\d]', '', s or '')
    return int(m) if m else None


async def con_muestra(b, W, H, tema, lang, mods):
    """Abre la app con sample() (el de la app, con el reloj fijo) cambiado por `mods` (JS que recibe `s`)."""
    ctx, pg, errs = await abrir(b, W=W, H=H, est_=est(lang=lang), tema=tema, lang=lang, reloj=RELOJ)
    e = await pg.evaluate(MUESTRA_JS, [mods, tema, lang])
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, e])
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)
    return ctx, pg, errs


async def leer_tu_mes(pg):
    await ir_tab(pg, 'savings')
    return await pg.evaluate(TU_MES)


async def c_libre(b):
    R = {}
    for (W, H) in ANCHOS:
        for tema in TEMAS:
            for lang in ('es', 'en'):
                pref = f'{lang}_{W}_{"n" if tema == "dark" else "d"}'
                debts_es = 'Tus deudas' if lang == 'es' else 'Your debts'
                # --- con deudas (control: la fila «Tus deudas» está, la línea no, «Lo que te queda» es ₡41,292)
                ctx, pg, errs = await con_muestra(b, W, H, tema, lang, "")
                con = await leer_tu_mes(pg); R[f'errores_con_{pref}'] = errs
                await ctx.close()
                ok(R, f'control_{pref}_con_deudas_hay_fila', con['hay'] and any(f.startswith(debts_es) for f in con['filas']), con.get('filas'))
                ok(R, f'control_{pref}_con_deudas_sin_linea', con['hay'] and con['linea'] is None, con.get('linea'))
                ok(R, f'control_{pref}_con_deudas_te_queda_41292', con['hay'] and digitos(con['total']) == 41292, con.get('total'))
                # --- todas en ₡0 con pago ₡520,000
                ctx, pg, errs = await con_muestra(b, W, H, tema, lang, "s.debts.forEach(d=>d.balance=0)")
                libre = await leer_tu_mes(pg); R[f'errores_libre_{pref}'] = errs
                bud = await pg.evaluate("()=>S.budget")
                await ctx.close()
                ok(R, f'control_{pref}_libre_pago_520000', bud == 520000, bud)
                ok(R, f'control_{pref}_libre_sin_fila_tus_deudas', libre['hay'] and not any(f.startswith(debts_es) for f in libre['filas']), libre.get('filas'))
                ok(R, f'control_{pref}_libre_te_queda_561292', libre['hay'] and digitos(libre['total']) == 561292, libre.get('total'))   # como en la v7.91
                L = libre.get('linea')
                esp = MN_FREE[lang].replace('{amount}', '₡520,000')
                ok(R, f'{pref}_linea_texto', bool(L) and n(L['texto']) == esp, [n(L['texto']) if L else None, esp])
                if L:
                    ok(R, f'{pref}_linea_no_se_toca', not L['boton'], L)
                    ok(R, f'{pref}_linea_cabe', L['dentro'] and not L['corta'] and libre['sw'] <= libre['cw'], [L, libre['sw'], libre['cw']])
                    # en el lugar de «Tus deudas»: después de la fila de lo básico y antes de la del ahorro
                    filas_txt = [h['txt'] for h in libre['hijos']]
                    i_l = L['indice']
                    i_ess = next((i for i, t_ in enumerate(filas_txt) if re.match(r'(Casa|Lo básico|Gastos básicos|Basic|Essentials|Home|Housing)', t_) or ('800,000' in t_ and i > 0)), None)
                    i_fund = next((i for i, t_ in enumerate(filas_txt) if re.match(r'(Ahorro|Emergency|Savings)', t_)), None)
                    ok(R, f'{pref}_linea_en_el_lugar_de_la_fila', i_fund is not None and 0 <= i_l < i_fund and (i_ess is None or i_l > i_ess), [i_ess, i_l, i_fund, filas_txt])
                else:
                    ok(R, f'{pref}_linea_no_se_toca', False, 'no hay línea')
                    ok(R, f'{pref}_linea_cabe', False, 'no hay línea')
                    ok(R, f'{pref}_linea_en_el_lugar_de_la_fila', False, 'no hay línea')
    # --- a 390, día, ES y EN: los casos de borde de 6aj.2.1
    for lang in ('es', 'en'):
        pref = f'{lang}_390_d'
        # sin deudas anotadas: nunca sale (con pago ₡520,000)
        ctx, pg, errs = await con_muestra(b, 390, 844, 'light', lang, "s.debts=[];s.payments=[];s.budget=520000")
        sin = await leer_tu_mes(pg); await ctx.close()
        ok(R, f'control_{pref}_sin_deudas_montaje', sin['hay'] and not any(f.startswith('Tus deudas') or f.startswith('Your debts') for f in sin['filas']), sin.get('filas'))
        ok(R, f'no_sale_{pref}_sin_deudas_anotadas', sin['hay'] and sin['linea'] is None, sin.get('linea'))
        # deudas en ₡0 pero pago de menos de ₡1: no sale
        ctx, pg, errs = await con_muestra(b, 390, 844, 'light', lang, "s.debts.forEach(d=>d.balance=0);s.budget=0.4")
        cero = await leer_tu_mes(pg); await ctx.close()
        ok(R, f'no_sale_{pref}_pago_menor_a_1', cero['hay'] and cero['linea'] is None, cero.get('linea'))
        # deudas en ₡0 con pago de ₡1: sale con ₡1
        ctx, pg, errs = await con_muestra(b, 390, 844, 'light', lang, "s.debts.forEach(d=>d.balance=0);s.budget=1")
        uno = await leer_tu_mes(pg); await ctx.close()
        esp = MN_FREE[lang].replace('{amount}', '₡1')
        ok(R, f'{pref}_pago_1_sale', bool(uno.get('linea')) and n(uno['linea']['texto']) == esp, [uno.get('linea') and n(uno['linea']['texto']), esp])
        # saldo de menos de medio céntimo cuenta como sin saldo
        ctx, pg, errs = await con_muestra(b, 390, 844, 'light', lang, "s.debts.forEach(d=>d.balance=0.004)")
        cent = await leer_tu_mes(pg); await ctx.close()
        ok(R, f'{pref}_saldo_menor_a_medio_centimo_sale', bool(cent.get('linea')) and n(cent['linea']['texto']) == MN_FREE[lang].replace('{amount}', '₡520,000'), cent.get('linea'))
        # una deuda con ₡1 de saldo y las demás en ₡0: todavía hay deudas, no sale
        ctx, pg, errs = await con_muestra(b, 390, 844, 'light', lang, "s.debts.forEach(d=>d.balance=0);s.debts[0].balance=1")
        una = await leer_tu_mes(pg); await ctx.close()
        ok(R, f'no_sale_{pref}_una_deuda_con_saldo', una['hay'] and una['linea'] is None, una.get('linea'))
    return R


# ================================================================ atras
EST_NAV = "()=>typeof tab==='undefined'?{tab:null,fuera:true,url:location.pathname}:({tab,y:Math.round(scrollY),h:(history.state||{}).h,len:history.length,pay:!!document.getElementById('payOrder'),fund:!!document.getElementById('fundProg')})"
FILA = '#payOrder [data-tab=progress][data-scroll=fundProg]'


async def preparar_atras(b, W, H, tema, lang='es'):
    ctx, pg, errs = await abrir(b, W=W, H=H, est_=est(lang=lang), tema=tema, lang=lang, reloj=RELOJ)
    e = await pg.evaluate(MUESTRA_JS, ["", tema, lang])
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, e])
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)
    return ctx, pg, errs


async def tocar_fila(pg, y_objetivo=170):
    """Baja Tu plata hasta que la fila quede a ~170 px del borde de arriba (y > 0) y la toca. Devuelve el y justo antes del toque."""
    await pg.evaluate("([sel,yo])=>{const e=document.querySelector(sel);const r=e.getBoundingClientRect();window.scrollTo(0,Math.max(0,r.top+scrollY-yo))}", [FILA, y_objetivo])
    await esperar(pg, 300)
    y = await pg.evaluate("()=>Math.round(scrollY)")
    await pg.click(FILA); await esperar(pg, 900)
    return y


async def atras(pg):
    await pg.go_back(); await esperar(pg, 900)
    return await pg.evaluate(EST_NAV)


async def flujo_principal(b, W, H, tema, lang, R, pref):
    ctx, pg, errs = await preparar_atras(b, W, H, tema, lang)
    try:
        ini = await pg.evaluate(EST_NAV)
        await ir_tab(pg, 'savings')
        y_antes = await tocar_fila(pg)
        en_prog = await pg.evaluate(EST_NAV)
        ok(R, f'control_{pref}_empieza_en_hoy', ini['tab'] == 'today', ini)
        ok(R, f'control_{pref}_la_fila_lleva_a_progreso', en_prog['tab'] == 'progress' and en_prog['fund'], en_prog)
        ok(R, f'control_{pref}_y_de_tu_plata_mayor_que_0', y_antes > 50, y_antes)
        a1 = await atras(pg)
        ok(R, f'{pref}_atras_1_tu_plata', a1['tab'] == 'savings' and a1['pay'], a1)
        ok(R, f'{pref}_atras_1_misma_altura', abs(a1['y'] - y_antes) <= 4, [a1['y'], y_antes])
        a2 = await atras(pg)
        ok(R, f'{pref}_atras_2_hoy', a2['tab'] == 'today', a2)
        R[f'errores_{pref}'] = errs
    finally:
        await ctx.close()


async def c_atras(b):
    R = {}
    for (W, H) in ANCHOS:
        for tema in TEMAS:
            await flujo_principal(b, W, H, tema, 'es', R, f'fila_{W}_{"n" if tema == "dark" else "d"}')
    await flujo_principal(b, 390, 844, 'light', 'en', R, 'fila_en_390_d')

    W, H, tema = 390, 844, 'light'
    # ---- con la pestaña de abajo en vez de la fila: Atrás → Hoy (como siempre)
    ctx, pg, errs = await preparar_atras(b, W, H, tema)
    await ir_tab(pg, 'savings'); await ir_tab(pg, 'progress')
    p0 = await pg.evaluate(EST_NAV)
    a = await atras(pg)
    ok(R, 'control_pestana_de_abajo_lleva_a_progreso', p0['tab'] == 'progress', p0)
    ok(R, 'control_pestana_de_abajo_atras_hoy', a['tab'] == 'today', a)
    await ctx.close()

    # ---- desde Hoy (la cajita del ahorro): Atrás → Hoy (venías de Hoy)
    ctx, pg, errs = await preparar_atras(b, W, H, tema)
    await pg.click('#fundMini'); await esperar(pg, 900)
    p0 = await pg.evaluate(EST_NAV)
    a = await atras(pg)
    ok(R, 'control_cajita_de_hoy_lleva_a_progreso', p0['tab'] == 'progress', p0)
    ok(R, 'control_cajita_de_hoy_atras_hoy', a['tab'] == 'today', a)
    await ctx.close()

    # ---- recargar en Progreso después de la fila: Hoy (no se recuerda nada)
    ctx, pg, errs = await preparar_atras(b, W, H, tema)
    await ir_tab(pg, 'savings'); await tocar_fila(pg)
    antes = await pg.evaluate(EST_NAV)
    await pg.reload(); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}"); await esperar(pg, 700)
    await cerrar_recorrido(pg)
    desp = await pg.evaluate(EST_NAV)
    ok(R, 'control_recargar_estaba_en_progreso', antes['tab'] == 'progress', antes)
    ok(R, 'recargar_vuelve_a_hoy', desp['tab'] == 'today', desp)
    # y Atrás después de recargar no lleva a Tu plata (no se recuerda nada)
    ir_p = await pg.evaluate("()=>1")
    await ir_tab(pg, 'progress')
    a = await atras(pg)
    ok(R, 'recargar_atras_no_recuerda_tu_plata', a['tab'] != 'savings', a)
    await ctx.close()

    # ---- después de la fila, la pestaña de abajo borra lo recordado: Tu plata → fila → Progreso → Deudas (abajo) → Atrás → Hoy
    ctx, pg, errs = await preparar_atras(b, W, H, tema)
    await ir_tab(pg, 'savings'); await tocar_fila(pg)
    await ir_tab(pg, 'debts')
    a = await atras(pg)
    ok(R, 'borra_pestana_de_abajo_atras_hoy', a['tab'] == 'today', a)
    await ctx.close()

    # ---- ... y el logo (lleva a Hoy) también: fila → Progreso → logo → pestaña Progreso de abajo → Atrás → Hoy
    ctx, pg, errs = await preparar_atras(b, W, H, tema)
    await ir_tab(pg, 'savings'); await tocar_fila(pg)
    logo = pg.locator('header [data-action=home], header .logo, header #logo, header [data-action=logo]')
    if await logo.count():
        await logo.first.click(); await esperar(pg, 700)
    else:
        await pg.evaluate("()=>{const l=document.querySelector('header .brand, header h1, header svg');if(l)l.click()}"); await esperar(pg, 700)
    en_hoy = await pg.evaluate(EST_NAV)
    await ir_tab(pg, 'progress')
    a = await atras(pg)
    ok(R, 'control_logo_lleva_a_hoy', en_hoy['tab'] == 'today', en_hoy)
    ok(R, 'borra_logo_atras_hoy', a['tab'] == 'today', a)
    await ctx.close()

    # ---- un solo paso (6aj.3.4): Tu plata → fila → Progreso → otro botón que salta a una tercera pestaña (Deudas) → Atrás: Progreso; otro Atrás: Hoy.
    # En la app no hay otra fila así hoy (solo la del ahorro cruza de una pestaña a otra): se hace con una copia de esa misma fila (data-action="tab")
    # puesta en Progreso, sin data-scroll, que apunta a Deudas. No comprobado con una fila real porque no existe.
    ctx, pg, errs = await preparar_atras(b, W, H, tema)
    await ir_tab(pg, 'savings'); y_tp = await tocar_fila(pg)
    await pg.evaluate("""()=>{const b=document.createElement('button');b.id='pruebaTercera';b.className='row-btn';b.setAttribute('data-action','tab');b.setAttribute('data-tab','debts');
      b.textContent='tercera';b.style.cssText='display:block;margin:16px';const f=document.getElementById('fundProg');f.parentNode.insertBefore(b,f)}""")
    await pg.evaluate("()=>{document.getElementById('pruebaTercera').scrollIntoView({block:'center'})}"); await esperar(pg, 300)
    await pg.click('#pruebaTercera'); await esperar(pg, 900)
    t3 = await pg.evaluate(EST_NAV)
    a1 = await atras(pg)
    a2 = await atras(pg)
    ok(R, 'control_tercera_lleva_a_deudas', t3['tab'] == 'debts', t3)
    ok(R, 'un_paso_atras_1_progreso', a1['tab'] == 'progress', a1)
    ok(R, 'un_paso_atras_2_hoy', a2['tab'] == 'today', a2)
    await ctx.close()
    return R


# ================================================================ correr
CASOS = [('k016', c_k016), ('libre', c_libre), ('atras', c_atras)]


async def correr():
    fallan, resumen = [], {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            t0 = asyncio.get_event_loop().time()
            try:
                R = await fn(b)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'v792' in l][-4:]}
            malos = resultado(R)
            ctl = [k for k in malos if es_control(k)]
            arr = [k for k in malos if not es_control(k)]
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:40]) + (f' (y {len(malos) - 40} más)' if len(malos) > 40 else '')
            R['_controles'] = 'pasan' if not ctl else 'FALLAN: ' + ', '.join(ctl)
            R['_comprobaciones'] = sum(1 for k in R if k.startswith('ok_'))
            R['_segundos'] = round(asyncio.get_event_loop().time() - t0, 1)
            # solo se imprime lo que importa: los ok_* que fallan y sus info_*; los que pasan se cuentan
            salida = {k: v for k, v in R.items() if not (k.startswith('ok_') and v is True)}
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **salida}, ensure_ascii=False, default=str)); sys.stdout.flush()
            resumen[nombre] = {'nuevo': 'pasa' if not arr else 'falla', 'controles': 'pasan' if not ctl else 'fallan',
                               'errores_consola': 'errores de consola' in malos, 'excepcion': 'excepcion' in R}
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v792/aj.py (spec 6aj)', 'casos': resumen, 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v792/aj.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
