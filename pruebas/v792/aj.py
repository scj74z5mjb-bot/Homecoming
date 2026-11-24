"""v792/aj.py · prueba independiente de la v7.92 (spec «## 6aj, v7.92», 6aj.1 a 6aj.4).

Regla 12: la escribió un agente que NO construyó la v7.92, desde el texto de 6aj.4 (y 6aj.1 a 6aj.3) y el diagnóstico K016, K013 y P064
(tablero-2026-11-01/filas.md). Los textos nuevos van escritos aquí, copiados del spec (sin etiquetas para la línea de Deudas): no se toman de la app.
De la app solo se usa para LLEGAR y LEER lo que ya existía en la v7.91: el estado en localStorage, sample(), las pestañas `.tabs [data-tab]`,
la fila del ahorro de «Tu mes» (`#payOrder [data-tab=progress][data-scroll=fundProg]`), la cajita de Hoy (`#fundMini`; desde la v7.114, spec
6bq.5b 2 y 7, ya no está y el control usa `#untilCard`, «Hasta tu día de pago», que lleva a Tu plata), `[data-step=under]`,
S, I18N (solo para el nombre de la fila «Tus deudas»), tab, history y simulate()/monthCost() para los controles.

Casos (SOLO=k016,libre,atras,borra_logo,borra_todo,borra_ejemplo,borra_arma,borra_restaurar,raya,desde elige):
  k016   6aj.1: pago igual a los intereses (al colón): Deudas (plan_eq / plan_eq_ins) y Hoy (st_eq_t / st_eq_b), ES y EN; ₡19,999 sigue «crece»; ₡20,001 sin aviso;
         préstamo con póliza igual; los redondeos del spec (₡20,000.40 igual; ₡20,000.50 no). 320, 390 y 440, día y noche, sin desbordes.
  libre  6aj.2: todas las deudas en ₡0 con pago ₡520,000: la línea de «Tu mes», sin fila «Tus deudas», «Lo que te queda» igual que en la v7.91 (₡561,292);
         sin deudas anotadas, o con pago de menos de ₡1, no sale. ES y EN, 320/390/440, día y noche.
  atras  6aj.3: Tu plata → fila del ahorro → Progreso → Atrás: Tu plata a la misma altura; otro Atrás: Hoy; con la pestaña de abajo, Atrás: Hoy;
         recargar en Progreso: Hoy; un solo paso; pestaña de abajo y logo borran lo recordado. 320/390/440, día y noche.
  Agregados después (6aj.2.2, 6aj.2.5 y 6aj.3.3 corregidos por los revisores; otro agente que tampoco construyó la v7.92):
  borra_logo, borra_todo, borra_ejemplo, borra_arma, borra_restaurar   6aj.3.3: Tu plata → fila → Progreso → logo / «Borrar todo» / «Datos de ejemplo» /
         terminar Armá tu plan / restaurar un archivo (se queda en Progreso): Atrás nunca vuelve a Tu plata (y, salvo restaurar, con la sonda de abajo).
  raya   6aj.2.2: la línea de la plata libre con el mismo padding, margen y raya de abajo (1 px) que las filas de «Tu mes», sin hueco. 320/390/440, día y noche.
  desde  6aj.2.5: el mes en que pagás la última deuda sigue la fila «Tus deudas · Pagadas este mes ✓» sin la línea; desde el siguiente día de pago, la línea.

Cada caso imprime un JSON con ok_* (lo nuevo: falla con la v7.91) y ok_control_* (pasan con las dos versiones). Termina con assert.
Uso:  cd pruebas && CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v792/aj.py [carpeta de la app]   (por defecto ../app)
      Las medidas se corren también con FONTCONFIG_FILE=$PWD/letra-angosta.conf.
"""
import asyncio, json, math, os, re, shutil, sys, tempfile, traceback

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


PLAN_EQ = {   # 6aj.1.4, con {interest}; desde 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios») sin «Con {pay} al mes,» y con «quien te prestó»
    'es': {'plan_eq': 'Los intereses (unos <strong>{interest}</strong> al mes) se comen todo tu pago: <span class=warn>así la deuda no baja.</span> Subir el pago o hablar con quien te prestó cambia eso.',
           'plan_eq_ins': 'Los intereses y las pólizas (unos <strong>{interest}</strong> al mes) se comen todo tu pago: <span class=warn>así la deuda no baja.</span> Subir el pago o hablar con quien te prestó cambia eso.',
           'warn': 'así la deuda no baja.', 'st_t': 'Tu pago solo cubre los intereses', 'st_b': 'Así la deuda no baja. Mirá tu plan.'},
    'en': {'plan_eq': 'The interest (about <strong>{interest}</strong> a month) takes all of your payment: <span class=warn>this way the debt does not go down.</span> Paying more or talking to whoever lent you the money changes that.',
           'plan_eq_ins': 'The interest and insurance (about <strong>{interest}</strong> a month) take all of your payment: <span class=warn>this way the debt does not go down.</span> Paying more or talking to whoever lent you the money changes that.',
           'warn': 'this way the debt does not go down.', 'st_t': 'Your payment only covers the interest', 'st_b': 'This way the debt does not go down. See your plan.'},
}
# lo que la v7.91 ya decía y sigue diciendo con el pago menor (v7.91, I18N plan_under / st_under_*), para los controles; desde 6v8.76, plan_under y plan_under_ins con el texto nuevo (sin {pay}, «quien te prestó»)
PLAN_UNDER = {
    'es': {'plan_under': 'Los intereses (unos <strong>{interest}</strong> al mes) son más que tu pago: <span class=warn>así la deuda crece.</span> Subir el pago o hablar con quien te prestó cambia eso.',
           'plan_under_ins': 'Los intereses y las pólizas (unos <strong>{interest}</strong> al mes) son más que tu pago: <span class=warn>así la deuda crece.</span> Subir el pago o hablar con quien te prestó cambia eso.',
           'st_t': 'Tu pago no cubre los intereses', 'st_b': 'Así la deuda crece. Mirá tu plan.'},
    'en': {'plan_under': 'The interest (about <strong>{interest}</strong> a month) is more than your payment: <span class=warn>this way the debt grows.</span> Paying more or talking to whoever lent you the money changes that.',
           'plan_under_ins': 'The interest and insurance (about <strong>{interest}</strong> a month) are more than your payment: <span class=warn>this way the debt grows.</span> Paying more or talking to whoever lent you the money changes that.',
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
        ok(R, f'{pref}_deudas_monto_en_negrita', bool(p) and p['strongs'] == [inter], p and p['strongs'])   # desde 6v8.76 (Wil 24 nov 19:00:47Z): {pay} ya no va en la frase; antes [pay, inter]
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

    # ---- desde Hoy (una cajita que lleva a otra pestaña): Atrás → Hoy (venías de Hoy)
    # v7.114 · spec 6bq.5b 2 (M2, Wilmer 11 nov 04:47:55Z): «Hoy con 2 cajitas. Se quitan "Ahorro de emergencia" y "Se va primero"… Quedan "Tu deuda,
    # en horas de trabajo" y "Hasta tu día de pago"», y 6bq.5b 7: «Las pruebas viejas que buscan lo quitado se actualizan citando esta regla».
    # La cajita del ahorro (#fundMini), que llevaba de Hoy a Progreso, ya no está, y en Hoy no queda ningún acceso a Progreso. El control se hace
    # con la cajita que queda y lleva a otra pestaña: «Hasta tu día de pago» (#untilCard → Tu plata). Lo que mide es lo mismo: al llegar desde Hoy,
    # Atrás vuelve a Hoy. Y se comprueba que Hoy está pintado y no trae #fundMini.
    ctx, pg, errs = await preparar_atras(b, W, H, tema)
    h0 = await pg.evaluate("()=>({tab,until:!!document.querySelector('#view #untilCard[data-tab=savings]'),mini:!!document.getElementById('fundMini')})")
    ok(R, 'control_hoy_sin_la_cajita_del_ahorro', h0['tab'] == 'today' and h0['until'] and not h0['mini'], h0)
    await pg.click('#view #untilCard'); await esperar(pg, 900)
    p0 = await pg.evaluate(EST_NAV)
    a = await atras(pg)
    ok(R, 'control_cajita_de_hoy_lleva_a_tu_plata', p0['tab'] == 'savings' and p0['pay'], p0)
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


# ================================================================ borra_* (6aj.3.3)
# Agregado después (2 nov, otro agente que tampoco construyó la v7.92), desde 6aj.3.3: «Tocar una pestaña de abajo o el logo, o cualquier otro camino
# que cambie de pestaña (también «Borrar todo», restaurar o terminar Armá tu plan), borra lo recordado. [...] cada dibujo de la pantalla con otra
# pestaña lo borra. Restaurar se queda en Progreso, así que lo borra aparte.»
# Cada caso: Tu plata → fila del ahorro → Progreso (Atrás recordaría Tu plata) → el camino X → dos lecturas en dos páginas distintas:
#   (a) «directo»: Atrás hasta llegar a la base (h = 0); ninguna parada puede ser Tu plata.
#   (b) «sonda» (logo, Borrar todo, ejemplo, Armá tu plan): justo después de X, otro dibujo de Progreso que no pasa por la pestaña de abajo ni por una
#       fila (`tab='progress';render()`, lo que hace restaurar o el respaldo al redibujar la pestaña en la que estás), y Atrás: tiene que ser Hoy.
#       Por qué la sonda: la única fila real que cruza de una pestaña a otra va a Progreso, y después del logo, «Borrar todo», el ejemplo o Armá tu plan
#       la app no vuelve a Progreso sin la barra de abajo (que ya borraba lo recordado en la v7.91 y en la v7.92). Sin la sonda, lo recordado que quedó
#       vivo no se ve con un Atrás real; con ella se ve si sigue vivo. No comprobado con un camino real de la app: no existe hoy.
# Los clics son de verdad (logo del encabezado, Ajustes › Más › «Borrar todo y empezar de cero», «Datos de ejemplo», «Restaurar un respaldo» con el
# selector de archivos, «Ver con datos de ejemplo» de la bienvenida). Armá tu plan se abre con wizOpen() (en Progreso no hay botón que lo abra) y
# se recorre con sus botones (Siguiente, Listo); si los botones no lo terminan, wizFinish() y se dice en info.
RUTA = "()=>typeof tab==='undefined'?{tab:null}:({tab,h:(history.state||{}).h,onb:typeof onb==='function'?onb():null,wiz:typeof wiz!=='undefined'&&!!wiz,set:typeof setScr!=='undefined'&&!!setScr})"


async def si_confirma(pg):
    if await pg.locator('#confirmYes').count() and await pg.is_visible('#confirmYes'):
        await pg.click('#confirmYes'); await esperar(pg, 900)
        return True
    return False


async def a_mas(pg):
    """Ajustes (engranaje del encabezado) › Más."""
    await pg.click('header [data-action=settings]'); await esperar(pg, 600)
    await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=ayuda] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla ayuda (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=more]'); await esperar(pg, 700)


async def x_logo(pg, info):
    await pg.click('header [data-action=home]'); await esperar(pg, 700)


async def x_borrar(pg, info):
    # fila 45 (spec 6v8.40): «Borrar todo y empezar de cero» está en la pantalla «Tus datos» de Ajustes
    await pg.click('header [data-action=settings]'); await esperar(pg, 600)
    await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 600)
    await pg.click('#sheet.open [data-action=reset]'); await esperar(pg, 500)
    info['confirmo'] = await si_confirma(pg)


async def x_ejemplo(pg, info):
    await a_mas(pg)
    await pg.click('#sheet [data-action=demo-load][data-k=base]'); await esperar(pg, 600)
    info['confirmo'] = await si_confirma(pg)


async def x_arma(pg, info):
    await pg.evaluate("()=>wizOpen()"); await esperar(pg, 700)
    pasos = []
    for _ in range(14):
        if not await pg.evaluate("()=>!!wiz"):
            break
        fin = pg.locator('[data-action=wiz-finish]:visible')
        if await fin.count():
            pasos.append('wiz-finish'); await fin.first.click(); await esperar(pg, 900); continue
        sig = pg.locator('[data-action=wiz-next]:visible, [data-action=wiz-choose]:visible')
        if await sig.count():
            pasos.append(await sig.first.get_attribute('data-action')); await sig.first.click(); await esperar(pg, 700); continue
        break
    info['pasos_arma'] = pasos
    if await pg.evaluate("()=>!!wiz"):
        info['arma_con_wizFinish'] = True
        await pg.evaluate("()=>wizFinish()"); await esperar(pg, 900)
    await si_confirma(pg)


async def x_restaurar(pg, info):
    datos = await pg.evaluate("()=>{const s=sample();s.onboarded=true;s.toured=true;s.tips={today:1,debts:1,savings:1,progress:1,money:1};s.name='';s.nameAsked=true;return JSON.stringify(s)}")
    carpeta = tempfile.mkdtemp(prefix='aj-restaurar-')
    ruta = os.path.join(carpeta, 'respaldo.json')
    with open(ruta, 'w', encoding='utf-8') as f:
        f.write(datos)
    try:
        await a_mas(pg)
        try:
            async with pg.expect_file_chooser(timeout=3000) as fc:
                await pg.click('#sheet [data-action=restore]')
            await (await fc.value).set_files(ruta)
            info['selector_de_archivos'] = True
        except Exception:
            info['selector_de_archivos'] = False
            await pg.set_input_files('#restoreFile', ruta)
        await esperar(pg, 700)
        info['confirmo'] = await si_confirma(pg)
    finally:
        shutil.rmtree(carpeta, True)


async def atras_hasta_la_base(pg, n=5):
    paradas = []
    for _ in range(n):
        st = await pg.evaluate(RUTA)
        if (st.get('h') or 0) == 0:
            break
        await pg.go_back(); await esperar(pg, 900)
        paradas.append(await pg.evaluate(RUTA))
    return paradas


async def despues_de_la_fila(b, x, info):
    ctx, pg, errs = await preparar_atras(b, 390, 844, 'light')
    await ir_tab(pg, 'savings')
    await tocar_fila(pg)
    info['antes'] = await pg.evaluate(RUTA)
    await x(pg, info)
    await cerrar_recorrido(pg)
    info['despues'] = await pg.evaluate(RUTA)
    return ctx, pg, errs


def caso_borra(nombre, x, sonda=True, control=None):
    async def c(b):
        R = {}
        # (a) directo
        info = {}
        ctx, pg, errs = await despues_de_la_fila(b, x, info)
        try:
            ok(R, f'control_{nombre}_la_fila_llevo_a_progreso', info['antes']['tab'] == 'progress' and (info['antes'].get('h') or 0) >= 2, info['antes'])
            if control:
                ok(R, f'control_{nombre}_{control[0]}', control[1](info['despues']), info)
            paradas = await atras_hasta_la_base(pg)
            info['atras'] = paradas
            ok(R, f'{nombre}_atras_no_vuelve_a_tu_plata', all(p.get('tab') != 'savings' for p in paradas), info)
            R[f'errores_{nombre}_directo'] = errs
        finally:
            await ctx.close()
        R['info_' + nombre + '_directo'] = info
        if not sonda:
            return R
        # (b) sonda: otro dibujo de Progreso y Atrás
        info = {}
        ctx, pg, errs = await despues_de_la_fila(b, x, info)
        try:
            if info['despues'].get('onb'):
                # después de «Borrar todo» queda la bienvenida: se sale con «Ver con datos de ejemplo» (botón de la bienvenida)
                await pg.click('#view [data-action=onb-demo]'); await esperar(pg, 900); await cerrar_recorrido(pg)
                # «Borrar todo» también borra los consejos vistos: sin esto, dibujar Progreso abre sus consejos (un paso más de Atrás que no es el de 6aj.3)
                await pg.evaluate("()=>{S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};save()}")
                info['salio_de_la_bienvenida'] = await pg.evaluate(RUTA)
            await pg.evaluate("()=>{tab='progress';render()}"); await esperar(pg, 700)
            info['sonda'] = await pg.evaluate(RUTA)
            ok(R, f'control_{nombre}_sonda_en_progreso', info['sonda']['tab'] == 'progress' and not info['sonda'].get('onb'), info['sonda'])
            await pg.go_back(); await esperar(pg, 900)
            info['atras_sonda'] = await pg.evaluate(RUTA)
            ok(R, f'{nombre}_sonda_atras_hoy_no_tu_plata', info['atras_sonda']['tab'] == 'today', info)
            R[f'errores_{nombre}_sonda'] = errs
        finally:
            await ctx.close()
        R['info_' + nombre + '_sonda'] = info
        return R
    return c


# ================================================================ raya (6aj.2.2)
# «como una línea de texto que no se toca, con el mismo aire y la misma raya de abajo que las filas». Se compara #mnFree (el nombre lo dio quien
# pidió la prueba; si no está, el elemento de texto con la frase) con las filas de «Tu mes» que tienen raya (todas menos la última):
# (la última fila de la lista no lleva raya y no cuenta) padding de arriba y de abajo iguales, margen de arriba y de abajo iguales, raya de abajo
# de 1 px con el mismo estilo y color; y sin hueco:
# el borde de abajo de la fila de antes toca el de arriba de la línea (como entre dos filas).
RAYA = """()=>{const o=document.getElementById('payOrder');if(!o)return {hay:false};
  let f=document.getElementById('mnFree');
  if(!f){const c=[...o.querySelectorAll('*')].filter(x=>/(Ya no ten[eé]s deudas|You have no debts left)/.test(x.innerText||''));f=c.sort((a,b)=>b.innerText.length-a.innerText.length).find(x=>x.parentElement===o)||c[0]||null}
  if(!f)return {hay:true,linea:null};
  const kids=[...o.children],i=kids.indexOf(f);
  const cs=e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect();return {pt:c.paddingTop,pb:c.paddingBottom,mt:c.marginTop,mb:c.marginBottom,
     bw:c.borderBottomWidth,bs:c.borderBottomStyle,bc:c.borderBottomColor,top:r.top,bot:r.bottom,cls:e.className,id:e.id}};
  const rb=kids.filter(k=>k!==f&&k.classList.contains('row-btn')),filas=rb.slice(0,-1).map(cs);   /* la última fila no lleva raya */
  return {hay:true,linea:cs(f),hijo_directo:f.parentElement===o,antes:i>0?cs(kids[i-1]):null,filas}}"""


async def c_raya(b):
    R = {}
    for (W, H) in ANCHOS:
        for tema in TEMAS:
            for lang in (('es', 'en') if W == 390 else ('es',)):
                pref = f'{lang}_{W}_{"n" if tema == "dark" else "d"}'
                ctx, pg, errs = await con_muestra(b, W, H, tema, lang, "s.debts.forEach(d=>d.balance=0)")
                await ir_tab(pg, 'savings')
                m = await pg.evaluate(RAYA)
                R[f'errores_raya_{pref}'] = errs
                await ctx.close()
                L = m.get('linea')
                ok(R, f'control_raya_{pref}_hay_linea_y_filas', bool(L) and len(m.get('filas') or []) >= 2, m)
                if not L or not m.get('filas'):
                    continue
                F = m['filas']
                # las filas entre sí son iguales (si no, «el aire de las filas» no es uno solo)
                ok(R, f'control_raya_{pref}_filas_parejas', all((x['pt'], x['pb'], x['bw'], x['bs'], x['bc']) == (F[0]['pt'], F[0]['pb'], F[0]['bw'], F[0]['bs'], F[0]['bc']) for x in F), F)
                ok(R, f'control_raya_{pref}_filas_raya_1px', F[0]['bw'] == '1px' and F[0]['bs'] != 'none', F[0])
                ok(R, f'raya_{pref}_mismo_padding', (L['pt'], L['pb']) == (F[0]['pt'], F[0]['pb']), [L, F[0]])
                ok(R, f'raya_{pref}_mismo_margen', (L['mt'], L['mb']) == (F[0]['mt'], F[0]['mb']), [L, F[0]])
                ok(R, f'raya_{pref}_raya_de_abajo_1px_igual', (L['bw'], L['bs'], L['bc']) == (F[0]['bw'], F[0]['bs'], F[0]['bc']), [L, F[0]])
                A = m.get('antes')
                ok(R, f'raya_{pref}_sin_hueco_con_la_fila_de_antes', bool(A) and abs(L['top'] - A['bot']) <= .5, [A, L])
    return R


# ================================================================ desde (6aj.2.5)
# «el mes en que pagás la última deuda, «Tu mes» sigue con la fila «Tus deudas · Pagadas este mes ✓», porque ese pago cuenta en el mes. La línea sale
# desde el siguiente día de pago». Datos: sample() (día de pago 24, pago al mes ₡520,000), las tres deudas en ₡0 y su último pago el 20 oct
# (₡140,000 + ₡165,000 + ₡215,000 = ₡520,000), dentro del período 24 set – 23 oct. Relojes: 21 y 23 oct (mismo mes: fila, sin línea);
# 24 oct, el día de pago, y 2 nov (mes siguiente: línea, sin fila). «Lo que te queda» el 21 oct: ₡41,292, como con deudas (el pago cuenta en el mes).
PAGADAS = ("s.debts.forEach(d=>d.balance=0);const m={d1:140000,d2:165000,d3:215000};"
           "s.debts.forEach((d,i)=>s.payments.push({id:'pz'+i,debt:d.id,date:'2026-10-20',total:m[d.id]||d.min,interest:0,ins:0}))")


async def muestra_con_reloj(b, W, H, tema, lang, mods, reloj):
    ctx, pg, errs = await abrir(b, W=W, H=H, est_=est(lang=lang), tema=tema, lang=lang, reloj=reloj)
    e = await pg.evaluate(MUESTRA_JS, [mods, tema, lang])
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, e])
    await pg.goto(BASE + '/index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await esperar(pg, 500)
    await cerrar_recorrido(pg)
    return ctx, pg, errs


async def c_desde(b):
    R = {}
    for lang in ('es', 'en'):
        debts_n = 'Tus deudas' if lang == 'es' else 'Your debts'
        for etiqueta, reloj, mismo_mes in (('21oct', '2026-10-21T10:00:00-06:00', True), ('23oct', '2026-10-23T22:00:00-06:00', True),
                                           ('24oct', '2026-10-24T10:00:00-06:00', False), ('2nov', '2026-11-02T10:00:00-06:00', False)):
            pref = f'{lang}_{etiqueta}'
            ctx, pg, errs = await muestra_con_reloj(b, 390, 844, 'light', lang, PAGADAS, reloj)
            m = await leer_tu_mes(pg)
            st = await pg.evaluate("()=>({live:S.debts.filter(d=>d.balance>.005).length,pagos:S.payments.filter(p=>p.date==='2026-10-20').length,payday:S.payday,budget:S.budget})")
            fila = await pg.evaluate("""(n)=>{const o=document.getElementById('payOrder');if(!o)return null;const r=[...o.querySelectorAll('.row-btn')].find(x=>(x.innerText||'').replace(/\\s+/g,' ').trim().startsWith(n));
              return r?r.innerText.replace(/\\s+/g,' ').trim():null}""", debts_n)
            R[f'errores_desde_{pref}'] = errs
            await ctx.close()
            ok(R, f'control_desde_{pref}_montaje', st['live'] == 0 and st['pagos'] == 3 and st['payday'] == 24 and st['budget'] == 520000, st)
            if mismo_mes:
                ok(R, f'desde_{pref}_mismo_mes_hay_fila_tus_deudas', bool(fila), m.get('filas'))
                if lang == 'es':
                    ok(R, f'desde_{pref}_mismo_mes_fila_pagadas_este_mes', bool(fila) and 'Pagadas ✓' in fila, fila)   # v7.116 · 6bw.4 (opción 13): «Pagadas ✓» (antes «Pagadas este mes ✓»)
                ok(R, f'desde_{pref}_mismo_mes_sin_linea', m['hay'] and m['linea'] is None, m.get('linea'))
                if etiqueta == '21oct':
                    ok(R, f'desde_{pref}_mismo_mes_te_queda_41292', digitos(m.get('total')) == 41292, m.get('total'))
            else:
                esp = MN_FREE[lang].replace('{amount}', '₡520,000')
                ok(R, f'desde_{pref}_mes_siguiente_linea', bool(m.get('linea')) and n(m['linea']['texto']) == esp, [m.get('linea') and n(m['linea']['texto']), esp])
                ok(R, f'desde_{pref}_mes_siguiente_sin_fila_tus_deudas', m['hay'] and not fila, fila)
    return R


# ================================================================ correr
CASOS = [('k016', c_k016), ('libre', c_libre), ('atras', c_atras),
         ('borra_logo', caso_borra('borra_logo', x_logo, control=('queda_en_hoy', lambda d: d['tab'] == 'today'))),
         ('borra_todo', caso_borra('borra_todo', x_borrar, control=('queda_en_la_bienvenida', lambda d: bool(d.get('onb'))))),
         ('borra_ejemplo', caso_borra('borra_ejemplo', x_ejemplo, control=('sale_de_progreso', lambda d: d['tab'] != 'progress' and not d.get('set')))),
         ('borra_arma', caso_borra('borra_arma', x_arma, control=('arma_terminado', lambda d: not d.get('wiz')))),
         ('borra_restaurar', caso_borra('borra_restaurar', x_restaurar, sonda=False, control=('se_queda_en_progreso', lambda d: d['tab'] == 'progress' and not d.get('set')))),
         ('raya', c_raya), ('desde', c_desde)]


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
