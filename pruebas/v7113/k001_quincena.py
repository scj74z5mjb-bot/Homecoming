"""v7113/k001_quincena.py · K001 (fila de fable-cierre/decisiones.md): la quincena suma siempre igual que «Lo que te queda».
Spec 6ad.2 (la decisión de Wilmer, tarjeta 1 nov 00:17:46Z: «Sí, que sumen siempre igual», y la nota E: G se reparte por la fecha) y 6an
(6an.1 a 6an.5: la cajita «Esta quincena», `#pfQNow`; 6bl.1: del 16 en adelante la cajita es «Lo que te queda»). Protege una regla YA construida.

Reglas escritas que se prueban (ninguna cifra esperada sale de una función de la app):
  · 6ad.2: sin grupos (PRO apagado) la tarjeta usa M = lo básico entero; `G = máx(0, Sg − M) + O` con los gastos del período (desde el último
    día de pago L hasta hoy). «Lo que te queda» = free − G, con free = salario − lo básico − ahorro (sin deudas ni gastos del año).
  · 6ad.2 (DECIDIDO 1 nov): las dos quincenas restan el mismo G que «Lo que te queda»: q1' + q2' = q1 + q2 − G = free − G. NO se compara cada
    mitad con la mitad de lo básico: un alquiler grande que cae entero en una mitad no da un «no alcanza» falso.
  · 6an.1/6an.5: del 1 al 15 la cajita `#pfQNow` es q1' + mín(0, q2'); la hoja `shQuin` tiene `#pfQB1` («Del 1 al 15») y `#pfQB2`
    («Del 16 al fin de mes»), cada una con su última fila «Queda» (q1' o q2').
  · Frases «no alcanza»: «No alcanza por» (`mn_short`, arriba) y «Esta quincena no alcanza por…» (`pf_q_short`, hoja) no salen cuando
    free − G ≥ 0 y la segunda mitad no queda corta.

Datos (por qué estos números): salario ₡850,000, lo básico ₡500,000, ahorro ₡100,000 al mes → free ₡250,000 (el de la fila K001). La
quincena entra con a1 = ₡425,000 la primera: q1 = 425,000 − 250,000 = ₡175,000; q2 = (850,000 − 425,000) − 250,000 − 100,000 = ₡75,000 (el
ahorro entero va en la segunda). El alquiler es ₡300,000, MÁS que la mitad de lo básico (₡250,000): así una cuenta que compara cada mitad con
su mitad de lo básico daría G de ₡50,000 y la suma ≠ ₡250,000. Con lo básico de ₡800,000 de los datos de ejemplo (mitad ₡400,000) el alquiler
cabría en su mitad y la prueba no distinguiría nada. Día de pago 30; PRO apagado; el alquiler va al grupo «casa» (un gasto de los 5 grupos).
  · alquiler30  el alquiler el 30 de octubre (día de pago); relojes 31 oct, 4 nov, 20 nov y 29 nov (todos en el período que empezó el 30 oct):
                «Lo que te queda» ₡250,000; caja «Del 1 al 15» + caja «Del 16 al fin de mes» = ₡250,000 (₡175,000 + ₡75,000); sin frase «no alcanza».
                ES y EN. (Con el 31 oct la mitad del alquiler cae del 16 al fin de mes: ahí una cuenta por mitades da G = ₡50,000.)
  · alquiler3   el alquiler el 3 de noviembre, reloj el 10: la cajita «Esta quincena» (`#pfQNow`) dice ₡175,000 «te queda» (q1' + mín(0, q2') =
                175,000 + 0) y la caja «Del 1 al 15» también; la suma de las cajas, ₡250,000. ES y EN. (Una cuenta por mitades da 125,000.)
  · azar        10 meses (enero a octubre de 2026), semilla fija, dos relojes por mes (uno del 1 al 15 y otro del 16 al 28): salario, básico, ahorro,
                día de pago, a1 y gastos (5 grupos y «Otros») al azar; el modelo (aquí abajo) calcula free − G; la suma de las dos cajas de la hoja
                = «Lo que te queda» (el texto de la pantalla, al colón) = el modelo.
  · control     las cuentas de arriba, sin navegador.

Prueba de que puede fallar (copias de app/index.html con UN cambio; APPDIR=carpeta; v7.113 d3c3c650, Chromium 1243):
  | mutante | cambio | resultado |
  | M1 | en proQuin: `Gh=bgState().G` → `Gh=Math.max(0,Bh-eh)+Qh` (la cuenta vieja de B9: cada mitad contra la mitad de lo básico) | falla alquiler30 (31 oct: caja 2 da ₡25,000 y la suma ₡200,000), alquiler3 (cajita ₡125,000) y azar |
  | M2 | en proQuin: `G2=Gh-G1` → `G2=0` (lo gastado del 16 en adelante no baja la segunda caja) | pasan alquiler30 y alquiler3; falla azar (m01_b, m02_b, m03_b, m05_b: la suma de las cajas ≠ lo que te queda) |
Con la v7.113 sin cambio pasa.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7113/k001_quincena.py      APPDIR=/ruta/copia python v7113/k001_quincena.py      SOLO=azar
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, datetime, os, random, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _k import (abrir, ir, esperar, ok, correr, async_playwright, CHROME, est_base, gasto, cifra, plata)  # noqa: E402

ESS, INC, FUND, A1 = 500000, 850000, 100000, 425000
HOJA_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const caja=k=>{const x=document.getElementById('pfQB'+k);if(!x)return null;const f=[...x.querySelectorAll('.runway')].map(r=>({a:N(r.children[0]&&r.children[0].textContent),b:N(r.children[1]&&r.children[1].textContent)}));
    return {queda:f.length?f[f.length-1]:null,filas:f.map(r=>r.a)}};
  const s=document.getElementById('sheet');return {abierta:!!s&&s.classList.contains('open'),c1:caja(1),c2:caja(2),texto:N(s&&s.innerText)}}"""
PANTALLA_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const mc=document.getElementById('moneyCard'),q=document.getElementById('pfQNow');
  const g=(e,s)=>{const x=e&&e.querySelector(s);return x?N(x.textContent):null};
  return {mc:mc?N(mc.innerText):null,big:g(mc,'.big'),qn:q?{eb:g(q,'.eyebrow'),num:g(q,'.num'),sub:g(q,'.sub')}:null,
    vista:N((document.getElementById('view')||document.body).innerText),
    short:t('pf_q_short',{amount:'@@'}).split('@@')[0].trim(),corto:t('mn_short')}}"""


def queda_de(c):
    return cifra(c['queda']['b']) if c and c.get('queda') else None


def estado_k(lang, gastos, a1=A1, payday=30, inc=INC, ess=ESS, fund=FUND):
    e = est_base(on=False, gastos=[gasto(i + 1, d, m, k) for i, (m, d, k) in enumerate(gastos)], q={'on': True, 'a': a1},
                 payday=payday, salary=inc, essentials=ess)
    e['fund'] = {'balance': 0, 'monthly': fund}
    e['lang'] = lang
    return e


async def leer_todo(pg, abrir_hoja=True):
    await ir(pg, 'savings')
    P = await pg.evaluate(PANTALLA_JS)
    H = None
    if abrir_hoja:
        await pg.evaluate("()=>shQuin()"); await esperar(pg, 700)
        H = await pg.evaluate(HOJA_JS)
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await esperar(pg, 400)
    return P, H


def queda_pantalla(P):
    """«Lo que te queda» como lo dice la pantalla: con signo menos si la tarjeta dice «No alcanza por»."""
    n = cifra(P['big'])
    return None if n is None else (-n if P['mc'] and P['mc'].startswith(P['corto']) else n)


def sin_no_alcanza(P, H):
    """Ni «No alcanza por» arriba ni «Esta quincena no alcanza por…» (ni «short by») en la hoja."""
    return not (P['mc'] or '').startswith(P['corto']) and P['corto'] not in P['vista'] and P['short'] not in (H['texto'] if H else '') and P['short'] not in P['vista']


# ---------------------------------------------------------------- el modelo (spec 6ad.2, escrito aparte de la app)
def periodo_desde(hoy, payday):
    """L: el último día de pago <= hoy (días 1 a 28, así que todos los meses lo tienen)."""
    if hoy.day >= payday:
        return datetime.date(hoy.year, hoy.month, payday)
    y, m = (hoy.year, hoy.month - 1) if hoy.month > 1 else (hoy.year - 1, 12)
    return datetime.date(y, m, payday)


def modelo(hoy, payday, inc, ess, fund, a1, gastos):
    """free, G, q1 y q2 de la quincena sin deudas ni gastos del año (6ad.2). gastos: [(monto, 'AAAA-MM-DD', grupo)]."""
    L = periodo_desde(hoy, payday)
    en = [(m, k) for m, d, k in gastos if L <= datetime.date.fromisoformat(d) <= hoy]
    Sg = sum(m for m, k in en if k != 'otros'); O = sum(m for m, k in en if k == 'otros')
    G = max(0, Sg - ess) + O
    free = inc - ess - fund
    e1 = ess // 2; e2 = ess - e1
    q1 = a1 - e1; q2 = (inc - a1) - e2 - fund
    return {'free': free, 'G': G, 'queda': free - G, 'q1': q1, 'q2': q2}


async def pagina(b, lang, e, reloj, tema='light', W=440, H=956):
    return await abrir(b, W, H, e, tema, lang, reloj=reloj)


# ---------------------------------------------------------------- casos
async def c_control(b):
    R = {}
    M = modelo(datetime.date(2026, 10, 31), 30, INC, ESS, FUND, A1, [(300000, '2026-10-30', 'casa')])
    ok(R, 'control_free_250000_G_0_queda_250000', (M['free'], M['G'], M['queda']) == (250000, 0, 250000), M)
    ok(R, 'control_q1_175000_q2_75000', (M['q1'], M['q2']) == (175000, 75000), M)
    ok(R, 'control_el_alquiler_pasa_la_mitad_de_lo_basico', 300000 > ESS // 2)
    ok(R, 'control_por_mitades_daria_otra_cuenta', max(0, 300000 - ESS // 2) == 50000)
    return R


async def c_alquiler30(b):
    R = {}
    for lang in ('es', 'en'):
        for hoy in ('2026-10-31', '2026-11-04', '2026-11-20', '2026-11-29'):
            pre = f'{lang}_{hoy[5:]}'
            e = estado_k(lang, [(300000, '2026-10-30', 'casa')])
            ctx, pg, errs = await pagina(b, lang, e, hoy + 'T10:00:00-06:00')
            P, H = await leer_todo(pg)
            ok(R, f'control_{pre}_hay_cajita_y_hoja', bool(P['qn']) and bool(H and H['abierta'] and H['c1'] and H['c2']), [P['qn'], H and H['abierta']])
            q = queda_pantalla(P); c1, c2 = queda_de(H['c1']), queda_de(H['c2'])
            ok(R, f'{pre}_lo_que_te_queda_250000', q == 250000, [P['big'], P['mc']])
            ok(R, f'{pre}_caja1_175000', c1 == 175000, [H['c1']])
            ok(R, f'{pre}_caja2_75000', c2 == 75000, [H['c2']])
            ok(R, f'{pre}_caja1_mas_caja2_igual_a_lo_que_te_queda', c1 is not None and c2 is not None and c1 + c2 == q == 250000, [c1, c2, q])
            ok(R, f'{pre}_sin_frase_no_alcanza', sin_no_alcanza(P, H), [P['mc'], P['short'], (H['texto'] or '')[-200:]])
            if errs:
                R.setdefault('errores_' + pre, []).extend(errs[:3])
            await ctx.close()
    return R


async def c_alquiler3(b):
    R = {}
    for lang in ('es', 'en'):
        pre = lang
        e = estado_k(lang, [(300000, '2026-11-03', 'casa')])
        ctx, pg, errs = await pagina(b, lang, e, '2026-11-10T10:00:00-06:00')
        P, H = await leer_todo(pg)
        ok(R, f'control_{pre}_hay_cajita_y_hoja', bool(P['qn']) and bool(H and H['c1'] and H['c2']), P['qn'])
        n = cifra(P['qn']['num']) if P['qn'] else None
        ok(R, f'{pre}_cajita_Esta_quincena_dice_175000', P['qn'] is not None and P['qn']['num'] == plata(175000), P['qn'])
        ok(R, f'{pre}_cajita_te_queda', P['qn'] is not None and P['qn']['sub'] == {'es': 'te queda', 'en': 'left'}[lang], P['qn'])
        ok(R, f'{pre}_cajita_igual_a_la_caja1_de_la_hoja', n == queda_de(H['c1']) == 175000, [n, H['c1']])
        c1, c2 = queda_de(H['c1']), queda_de(H['c2'])
        ok(R, f'{pre}_cajas_suman_250000_que_es_lo_que_te_queda', (c1, c2, queda_pantalla(P)) == (175000, 75000, 250000), [c1, c2, P['big']])
        ok(R, f'{pre}_sin_frase_no_alcanza', sin_no_alcanza(P, H), [P['mc'], (H['texto'] or '')[-200:]])
        if errs:
            R.setdefault('errores_' + pre, []).extend(errs[:3])
        await ctx.close()
    return R


GRUPOS = ['casa', 'comida', 'pasajes', 'familia', 'gustos', 'otros']


def escenarios():
    """10 meses (enero a octubre de 2026), 2 relojes por mes, semilla fija. Todo en colones enteros."""
    rnd = random.Random(7113001)
    out = []
    for mes in range(1, 11):
        for mitad in (1, 2):
            dia = rnd.randint(1, 15) if mitad == 1 else rnd.randint(16, 28)
            hoy = datetime.date(2026, mes, dia)
            payday = rnd.choice([1, 5, 15, 24, 28])
            inc = rnd.randrange(600000, 2000001, 10000)
            ess = rnd.randrange(int(inc * .3), int(inc * .65), 10000)
            fund = rnd.choice([0, 0, 20000, 50000, 100000])
            if inc - ess - fund < 50000:
                fund = 0
            a1 = rnd.randrange(10000, inc - 10000, 10000)
            L = periodo_desde(hoy, payday)
            n = rnd.randint(2, 7); gs = []
            for _ in range(n):
                f = L + datetime.timedelta(days=rnd.randint(-3, (hoy - L).days))   # algunos antes del período: no cuentan
                if f > hoy:
                    f = hoy
                tope = ess if rnd.random() < .25 else int(ess * .5)
                gs.append((rnd.randrange(5000, max(10000, tope), 5000), f.isoformat(), rnd.choice(GRUPOS)))
            out.append({'id': f'm{mes:02d}_{"a" if mitad == 1 else "b"}', 'hoy': hoy, 'payday': payday, 'inc': inc, 'ess': ess, 'fund': fund, 'a1': a1, 'gastos': gs})
    return out


async def c_azar(b):
    R = {}
    esc = escenarios()
    con_g = sum(1 for s in esc if modelo(s['hoy'], s['payday'], s['inc'], s['ess'], s['fund'], s['a1'], s['gastos'])['G'] > 0)
    neg = sum(1 for s in esc if modelo(s['hoy'], s['payday'], s['inc'], s['ess'], s['fund'], s['a1'], s['gastos'])['queda'] < 0)
    ok(R, 'control_hay_20_escenarios_con_G_y_sin_G', len(esc) == 20 and 4 <= con_g <= 16, [len(esc), con_g])
    R['info_con_G_mayor_que_0'] = con_g; R['info_con_queda_negativo'] = neg
    for s in esc:
        lang = 'en' if s['id'].endswith('b') else 'es'
        M = modelo(s['hoy'], s['payday'], s['inc'], s['ess'], s['fund'], s['a1'], s['gastos'])
        e = estado_k(lang, s['gastos'], s['a1'], s['payday'], s['inc'], s['ess'], s['fund'])
        ctx, pg, errs = await pagina(b, lang, e, s['hoy'].isoformat() + 'T10:00:00-06:00')
        P, H = await leer_todo(pg)
        pre = s['id']
        ok(R, f'control_{pre}_hay_cajita_y_hoja', bool(P['qn']) and bool(H and H['c1'] and H['c2']), [P['qn'], H and H['abierta']])
        q = queda_pantalla(P); c1, c2 = queda_de(H['c1']), queda_de(H['c2'])
        ok(R, f'{pre}_lo_que_te_queda_igual_al_modelo', q == M['queda'], [P['big'], M])
        ok(R, f'{pre}_caja1_mas_caja2_igual_a_lo_que_te_queda', c1 is not None and c2 is not None and c1 + c2 == q, [c1, c2, q, M])
        if s['hoy'].day >= 16:
            n = cifra(P['qn']['num']) if P['qn'] else None
            if P['qn'] and P['qn']['sub'] == {'es': 'te falta', 'en': 'short'}[lang]:
                n = -n if n is not None else None
            ok(R, f'{pre}_desde_el_16_la_cajita_es_lo_que_te_queda', n == q, [P['qn'], q])
        if errs:
            R.setdefault('errores_' + pre, []).extend(errs[:3])
        await ctx.close()
    return R


CASOS = [('control', c_control), ('alquiler30', c_alquiler30), ('alquiler3', c_alquiler3), ('azar', c_azar)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'v7113/k001_quincena.py (K001, spec 6ad.2 y 6an)'))
