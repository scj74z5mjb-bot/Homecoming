"""v7113/meses.py · spec 6bl.3 (v7.113; Wilmer eligió «Meses de calendario en todo», 10 nov 02:20:32Z): los meses que faltan son meses de
calendario en todas las pantallas. Cambia F2 («Reglas exactas de la fecha quieta»): «en N meses» ya no es N = meses del plan.

Regla (del spec; la referencia está escrita aquí, con el motor propio de v7112/_motor_propio.py, que sale del spec §3, sin leer simulate()):
  «Terminás» = este mes + (meses del plan − 1)  (C1 a C6, F1 a F6, sin corrimiento).   N = meses de calendario entre este mes y el mes de esa
  fecha = meses del plan − 1.   Hoy es el 28 oct 2026 (reloj fijo), así que N = (año×12 + mes de la fecha) − (2026×12 + oct).
Cada caso arma dos deudas («Tarjeta chica», la más pequeña y barata, y «Préstamo») con saldos buscados para que el plan termine en M meses
(M = 1, 2, 13, 14 y 22, o sea N = 0, 1, 12, 13 y 21), con el pago de este mes anotado (el mínimo del préstamo, antes de empezar el mes la
base es la misma: F1/F3) y sin anotar. En cada caso el N sale de la FECHA que muestra esa pantalla y de la cuenta del modelo; los dos tienen
que dar lo mismo en cada pantalla:
  deudas   Deudas › Tu plan: «Terminás todo en unos {n} meses.»          (con N = 0 y 1, los textos de la opción A del spec: «Terminás todo este
           mes.» y «Terminás todo en 1 mes.»; en inglés «Everything is paid this month.» y «… in 1 month.»)
  p2       Armá tu plan, paso 2 (con 0 de más): «Pagando {mins} al mes, terminás en {n} meses ({fecha}).» / «este mes ({fecha})» / «en 1 mes ({fecha})»;
           con lo de más y mínimos que no terminan (caso «ends»): «Con eso terminás …»
           (v7.116, spec 6bu.9: si al escribir 0 el campo cambia y los mínimos ya pagan todo este mes, caso n0_sin, la línea es el aviso
           «Con ese monto pagás todas tus deudas de una vez.» y no lleva fecha; con la v7.115 sale la frase y el caso falla)
  p4       paso 4: «la ves en cero en {n} meses» de la primera deuda (= en que mes la deuda queda en cero del paso 5, menos el mes de hoy)
  p5       paso 5: debajo de «Terminás» (fecha corta): «en {n} meses», «en 1 mes» o «este mes»; «{deuda} queda en cero en {fecha}»
  tus_int  Progreso › Tus intereses: «terminás en 1 año y 7 meses» con tu plan, y con solo el mínimo (el más largo de los planes de cada
           deuda sola, menos 1)
  tu_lista Progreso › Tu lista: cada deuda, su «en … » y su fecha corta; la última dice lo mismo que «Tus intereses» con tu plan
Textos de N≥2 en años: tlIn («en 1 año y 9 meses»); en los demás sitios, «en 21 meses».

Prueba de que puede fallar: la v7.112 (git archive 86723f82 app → carpeta, APPDIR=carpeta) da N = meses del plan (uno de más) en Deudas, paso 2,
paso 4, paso 5 y «Tus intereses» (los 18 casos en rojo); en Tu lista ya era de calendario. Con N = 0 y 1 dice «en 1 mes» / «unos 2 meses» en vez de «este mes» / «en 1 mes».
Mutante: una copia con `function calN(m,sh=0){return m;}` falla igual. Casos «n21_…»: el plan termina en 22 meses, N = 21; «a0» y «a1»: la primera deuda queda
en cero este mes y el mes que viene; «ends»: los mínimos solos no terminan (wz2_ends); «_con_»: con un pago de este mes anotado.
Armá tu plan lee los mínimos de lo guardado hoy: tras un pago a medias a una deuda chica el «Pagando {mins}» baja y el paso 2 deja de ser el de Deudas;
en esos casos el paso 2 no se compara (v_p2 lo dice); los pasos 4 y 5 usan el pago de Deudas y sí se comparan.
Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7113/meses.py          APPDIR=/ruta/app python v7113/meses.py          SOLO=n21_sin,n0_con_en
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
if os.environ.get('APPDIR') and not os.environ.get('APP'):
    os.environ['APP'] = os.environ['APPDIR']
sys.path.insert(0, os.path.join(AQUI, '..', 'v7112'))
import _k063cifras as K  # noqa: E402
from _k063cifras import (deuda, estado, norm, ok, JS_PASO, correr, money)  # noqa: E402
from _motor_propio import plan  # noqa: E402

HOY = 2026 * 12 + 9      # oct 2026 (reloj fijo de _k063cifras: 28 oct 2026)
MES_ES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'setiembre', 'octubre', 'noviembre', 'diciembre']
MES_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
ABR_ES = ['ene.', 'feb.', 'mar.', 'abr.', 'may.', 'jun.', 'jul.', 'ago.', 'set.', 'oct.', 'nov.', 'dic.']
ABR_EN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


# ---------------------------------------------------------------- fechas y textos (del spec)
def fecha_larga(N, lang):
    y, m = divmod(HOY + N, 12)
    return f'{MES_ES[m]} de {y}' if lang == 'es' else f'{MES_EN[m]} {y}'


def fecha_corta(N, lang):
    y, m = divmod(HOY + N, 12)
    return f'{(ABR_ES if lang == "es" else ABR_EN)[m]} {y}'


def n_de_fecha(texto, lang, corta=False):
    """el N que sale de una fecha escrita en pantalla: (año×12 + mes) − (2026×12 + oct); None si no hay fecha."""
    meses = (ABR_ES if lang == 'es' else ABR_EN) if corta else (MES_ES if lang == 'es' else MES_EN)
    for i, nm in enumerate(meses):
        pat = (re.escape(nm) + r'\s+(\d{4})') if (corta or lang == 'en') else (re.escape(nm) + r'\s+de\s+(\d{4})')
        mm = re.search(r'(?<![A-Za-zñáéíóú.])' + pat, texto)
        if mm:
            return int(mm.group(1)) * 12 + i - HOY
    return None


def n_de_texto(s):
    """«este mes»/«this month» → 0; «en 1 año y 9 meses» → 21; «en 21 meses» → 21; None si no hay."""
    s = (s or '').lower()
    if 'este mes' in s or 'this month' in s:
        return 0
    y = re.search(r'(\d+)\s+(?:años?|years?)', s)
    m = re.search(r'(\d+)\s+(?:meses|mes|months?)', s)
    if not y and not m:
        return None
    return (int(y.group(1)) * 12 if y else 0) + (int(m.group(1)) if m else 0)


def en_meses(n, lang):          # paso 2, 4 y 5: «este mes», «en 1 mes», «en 21 meses»
    if lang == 'es':
        return 'este mes' if n == 0 else 'en 1 mes' if n == 1 else f'en {n} meses'
    return 'this month' if n == 0 else 'in 1 month' if n == 1 else f'in {n} months'


def en_lista(n, lang):          # Tu lista y Tus intereses: «este mes», «en 1 mes», «en 1 año y 9 meses» (tlIn)
    if n == 0:
        return 'este mes' if lang == 'es' else 'this month'
    y, m = divmod(n, 12)
    if lang == 'es':
        Y = '' if not y else f'{y} año' if y == 1 else f'{y} años'
        M = '' if not m else f'{m} mes' if m == 1 else f'{m} meses'
        return 'en ' + (f'{Y} y {M}' if Y and M else Y or M)
    Y = '' if not y else f'{y} year' if y == 1 else f'{y} years'
    M = '' if not m else f'{m} month' if m == 1 else f'{m} months'
    return 'in ' + (f'{Y} and {M}' if Y and M else Y or M)


def frase_deudas(n, lang):      # opción A del spec para 0 y 1
    if lang == 'es':
        return 'Terminás todo este mes.' if n == 0 else 'Terminás todo en 1 mes.' if n == 1 else f'Terminás todo en unos {n} meses.'
    return ('Everything is paid this month.' if n == 0 else 'Everything is paid in 1 month.' if n == 1
            else f'Everything is paid in about {n} months.')


def frase_p2(n, lang, mins, ends):
    d = fecha_larga(n, lang)
    x = (f'este mes ({d})' if n == 0 else f'en 1 mes ({d})' if n == 1 else f'en {n} meses ({d})') if lang == 'es' else \
        (f'this month ({d})' if n == 0 else f'in 1 month ({d})' if n == 1 else f'in {n} months ({d})')
    if lang == 'es':
        return f'Con eso terminás {x}.' if ends else f'Pagando {mins} al mes, terminás {x}.'
    return f'With that you finish {x}.' if ends else f'Paying {mins} a month, you finish {x}.'


# v7.116 · spec 6bu.11 (aprobado por Wil): el aviso de 6bu.9, «lo de más que paga todo de una vez»
WZ_BUDGET_ALL = {'es': 'Con ese monto pagás todas tus deudas de una vez.', 'en': 'With that amount you pay off all your debts at once.'}


# ---------------------------------------------------------------- el diseño de cada caso (deudas que terminan en M meses)
MINS = 15000


def diseno(M, kind):
    """(deudas con el saldo de inicio de mes, pago al mes S.budget, lo de más, plan del motor con ese pago).
    'zero': sin lo de más, el plan termina en M meses. 'a0' y 'a1': «Tarjeta chica» queda en cero este mes y el mes que viene y el plan
    entero termina en M meses. 'ends': los mínimos solos no terminan; con lo de más (menos que los mínimos) el plan termina en M meses."""
    if kind == 'ends':
        A = deuda('a', 'Tarjeta chica', 3000, 1000, 10, apr=12)
        for b_bal in range(20000, 300000, 4000):
            B = deuda('b', 'Préstamo', b_bal, 1000, 20, type='loan', apr=48)
            # los mínimos solos no terminan ni con los saldos de inicio de mes ni con los que quedan guardados tras el pago de este mes
            if any(plan(ds, 2000, 'snowball', tope=80)['ok'] for ds in ([A, B], estado_caso([A, B], True, 3000, 'es', 'light', 'a')['debts'])):
                continue
            for extra in range(100, 2000, 100):
                P = plan([A, B], 2000 + extra, 'snowball', tope=80)
                if P['ok'] and P['meses'] == M:
                    return [A, B], 2000 + extra, extra, P
        raise AssertionError('sin diseño ends para M=%d' % M)
    a_bal = {'a0': 2000, 'a1': 5000}.get(kind) or (2000 if M == 1 else min(30000, 2500 * M))
    A = deuda('a', 'Tarjeta chica', a_bal, 3000, 10, apr=12)
    for b_bal in range(8000 if M == 1 else a_bal + 1000, 900000, 100):
        B = deuda('b', 'Préstamo', b_bal, 12000, 20, type='loan', apr=30)
        P = plan([A, B], MINS, 'snowball')
        if P['ok'] and P['meses'] == M and P['fin']['a'] <= M and (kind not in ('a0', 'a1') or P['fin']['a'] == int(kind[1]) + 1):
            return [A, B], MINS, 0, P
    raise AssertionError('sin diseño para M=%d %s' % (M, kind))


def solo_min(debts):
    """«Solo el mínimo» (6bf.2): cada deuda sola con su mínimo, desde este mes; el más largo."""
    ms = []
    for d in debts:
        P = plan([d], d['min'], 'snowball')
        if not P['ok']:
            return None
        ms.append(P['meses'])
    return max(ms)


def interes_mes(bal, apr):
    from fractions import Fraction
    c = Fraction(str(bal)) * 100 * Fraction(str(apr)) / 1200
    return int((c + Fraction(1, 2)) // 1) / 100


def minimos_armado(guardadas):
    """C4: el mínimo de cada deuda, hacia arriba al colón; si debe menos, lo que debe ese mes (saldo + interés del mes), también hacia arriba."""
    import math
    t = 0
    for d in guardadas:
        deb = d['balance'] + interes_mes(d['balance'], d['apr'])
        t += math.ceil(min(d['min'], math.ceil(round(deb, 2) - 1e-9)) - 1e-9) if deb > 0.005 else 0
    return t


def estado_caso(debts, paga, budget, lang, tema, quien='b'):
    ds = [dict(d) for d in debts]
    B = next(d for d in ds if d['id'] == quien)
    it = interes_mes(B['balance'], B['apr'])
    pagos = [{'id': 'p0', 'debt': 'b', 'date': '2026-09-05', 'total': 12000, 'interest': 5000, 'ins': 0}]   # historia: los intereses de este año
    if paga:
        tot = min(B['min'], int(B['balance'] // 2))   # el mínimo del préstamo, o la mitad de lo que debe si es poco (un pago a medias también vale: F3)
        itp = min(it, tot)                            # el interés del pago nunca pasa del pago; el capital es lo demás (F1)
        pagos.append({'id': 'p1', 'debt': quien, 'date': '2026-10-05', 'total': tot, 'interest': itp, 'ins': 0})
        B['balance'] = round(B['balance'] - (tot - itp), 2)
    e = estado(ds, budget, lang=lang, tema=tema)
    e['payments'] = pagos
    return e


# ---------------------------------------------------------------- lo que se lee
async def leer_deudas(pg):
    await pg.locator('#nav [data-tab=debts]').first.click(); await pg.wait_for_timeout(500)
    return await pg.evaluate("()=>{const c=document.getElementById('planCard');return c?c.innerText:null}")


async def leer_p2(pg, extra):
    """(paso, la nota del resultado, lo que el campo traía antes de escribir). v7.116: devuelve también la nota entera (todas las .brk-note)."""
    st = await pg.evaluate(JS_PASO, 2); await pg.wait_for_timeout(400)
    antes = await pg.evaluate("()=>{const e=document.getElementById('wBudget');return e?e.value:null}")
    await pg.fill('#wBudget', str(extra)); await pg.wait_for_timeout(600)
    return st, await pg.evaluate("()=>{const e=[...document.querySelectorAll('#wBudgetR .brk-note')];return e.length?e.map(x=>x.innerText).join(' '):null}"), antes


async def leer_p4(pg):
    st = await pg.evaluate(JS_PASO, 4); await pg.wait_for_timeout(500)
    return st, await pg.evaluate("()=>{const w=document.querySelector('.wiz .wz-why');return w?w.innerText:null}")


async def leer_p5(pg):
    st = await pg.evaluate(JS_PASO, 5); await pg.wait_for_timeout(600)
    d = await pg.evaluate("""()=>{const n=s=>(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
      const k=[...document.querySelectorAll('.wiz .wz-stat')].map(c=>({k:n((c.querySelector('.wz-k')||{}).textContent),v:n((c.querySelector('.wz-v')||{}).textContent),h:n((c.querySelector('.wz-h')||{}).textContent)}));
      return {stats:k,todo:n(document.querySelector('.wiz').innerText),empieza:n(((document.querySelector('.wz-starts .wz-v'))||{}).textContent)}}""")
    return st, d


async def leer_progreso(pg):
    await pg.locator('#nav [data-tab=progress]').first.click(); await pg.wait_for_timeout(700)
    tl = await pg.evaluate("""()=>{const n=s=>(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
      return [...document.querySelectorAll('#tuLista .tl-row')].map(r=>({name:n((r.querySelector('.tl-name')||{}).textContent),en:n((r.querySelector('.tl-cdi b')||{}).textContent),mo:n((r.querySelector('.tl-mo')||{}).textContent)}))}""")
    cmp_ = None
    if await pg.locator('#intCard [data-action=intereses]').count():
        await pg.locator('#intCard [data-action=intereses]').first.click(); await pg.wait_for_timeout(800)
        cmp_ = await pg.evaluate("""()=>{const n=s=>(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
          return [...document.querySelectorAll('#sheet #intCmp .runway')].map(r=>({lab:n(r.querySelector('span').childNodes[0].textContent),sub:n((r.querySelector('small')||{}).textContent)}))}""")
    return tl, cmp_


# ---------------------------------------------------------------- un caso
async def un_caso(N, R, tg, M, paga, lang, tema, W, kind='zero'):
    n = M - 1
    debts, budget, extra, P = diseno(M, kind)
    ok(R, f'{tg}_premisa', P['ok'] and P['meses'] == M, {'meses': P['meses'], 'fin': P['fin']})
    nA, nB = P['fin']['a'] - 1, P['fin']['b'] - 1
    sm = solo_min(debts)
    if kind != 'ends':
        ok(R, f'{tg}_premisa_solo', sm is not None and sm >= M, sm)
    quien = 'a' if kind == 'ends' else 'b'      # en «ends» el préstamo no cubre ni su interés: se anota el pago a la tarjeta
    e = estado_caso(debts, paga, budget, lang, tema, quien)
    # lo que ve Armá tu plan: los mínimos de lo guardado hoy (C4) y, de ahí, el plan desde la base del mes (los saldos de inicio de mes)
    mins = minimos_armado(e['debts'])
    Pw = plan(debts, mins + (extra if kind == 'ends' else 0), 'snowball')
    ok(R, f'{tg}_premisa_armado', Pw['ok'], {'mins': mins})
    nw = Pw['meses'] - 1
    mins_sin = minimos_armado(estado_caso(debts, False, budget, lang, tema, quien)['debts'])
    # Armá tu plan lee los mínimos de lo guardado hoy: tras un pago a medias de una deuda chica el mínimo baja y el pago «al mes» del paso 2
    # ya no es el de Deudas (no lo fija el spec 6bl.3). Ahí el paso 2 no se compara; los pasos 4 y 5 usan el pago de Deudas (lo que sobra
    # sobre los mínimos viene escrito en el campo del paso 2) y sí se comparan.
    p2_sale = not (paga and mins != mins_sin)
    p4_sale = kind == 'a1' or (kind == 'zero' and M >= 13)
    R['v_diseno'] = {'M': M, 'N': n, 'saldos_inicio_de_mes': [d['balance'] for d in debts], 'guardados': [d['balance'] for d in e['debts']],
                     'extra': extra, 'solo_min_meses': sm, 'cuando_cae_cada_una': P['fin'], 'termina': fecha_larga(n, lang),
                     'paga_este_mes': paga, 'armado': {'mins': mins, 'N': nw}}
    pg = await N.abrir(e, W, 844, caso=tg)
    # --- Deudas
    pc = await leer_deudas(pg)
    mm = re.search(r'(Terminás todo[^.]*\.|Everything is paid[^.]*\.)', pc or '')
    v = norm(mm.group(1)) if mm else None
    ok(R, f'{tg}_deudas', v == frase_deudas(n, lang), {'visto': v, 'esperado': frase_deudas(n, lang)})
    R['v_deudas_n'] = n_de_texto(v)
    # --- Armá tu plan, paso 2
    nd = None
    if p2_sale:
        escrito = extra if kind == 'ends' else 0
        st, nota, antes = await leer_p2(pg, escrito)
        # v7.116 · spec 6bu.9 (b2-7; 116-Q56 a Q58): si la persona cambió el campo (lo escrito no es lo que traía) y con los mínimos más lo
        # escrito el plan termina este mes (modelo: Pw de 1 mes; las deudas tienen saldo, así que con ₡0 no termina y no es «sin nada que
        # pagar»), la línea del resultado es el aviso wz_budget_all (texto de 6bu.11) y no la frase con la fecha.
        todo = Pw['meses'] == 1 and str(antes) != str(escrito)
        esp2 = WZ_BUDGET_ALL[lang] if todo else frase_p2(nw, lang, money(mins * 100), kind == 'ends')
        ok(R, f'{tg}_p2', st == 2 and norm(nota) == esp2, {'paso': st, 'visto': norm(nota), 'esperado': esp2, 'campo_antes': antes, 'escrito': escrito})
        if todo:
            R[f'v_{tg}_p2_n'] = 'el aviso de 6bu.9 no lleva fecha: no se compara N'
        else:
            sin_par = re.sub(r'\(.*?\)', '', nota or '')
            nd = n_de_fecha(nota or '', lang)
            ok(R, f'{tg}_p2_n_igual_a_su_fecha', nd == nw and n_de_texto(sin_par) == nd,
               {'N_de_la_fecha': nd, 'N_del_texto': n_de_texto(sin_par), 'esperado': nw})
    else:
        R['v_p2'] = 'no se compara: mínimos %d (con el pago) y %d (sin él)' % (mins, mins_sin)
    if kind != 'ends':
        # --- paso 4
        st, why = await leer_p4(pg)
        rx = r'la ves en cero (.+?)\.' if lang == 'es' else r'you see it at zero (.+?)\.'
        mw = re.search(rx, norm(why))
        m4 = mw.group(1) if mw else None
        if p4_sale:
            ok(R, f'{tg}_p4_texto', st == 4 and m4 == en_meses(nA, lang), {'paso': st, 'visto': norm(why), 'esperado': en_meses(nA, lang)})
        else:
            R['v_p4'] = {'paso': st, 'nota': 'sin elección de camino, no hay paso 4'}
        # --- paso 5
        st, d5 = await leer_p5(pg)
        stats = d5['stats']
        fin_s = next((x for x in stats if x['k'] in ('Terminás', 'You finish')), None)
        ok(R, f'{tg}_p5_terminas', st == 5 and fin_s is not None and fin_s['v'] == fecha_corta(n, lang), {'paso': st, 'stats': stats, 'esperado': fecha_corta(n, lang)})
        ok(R, f'{tg}_p5_en', fin_s is not None and fin_s['h'] == en_meses(n, lang), {'visto': fin_s and fin_s['h'], 'esperado': en_meses(n, lang)})
        R['v_p5_n'] = n_de_texto(fin_s['h']) if fin_s else None
        ok(R, f'{tg}_p5_n_igual_a_su_fecha', fin_s is not None and n_de_fecha(fin_s['v'], lang, corta=True) == n_de_texto(fin_s['h']) == n,
           {'N_de_la_fecha': n_de_fecha(fin_s['v'], lang, True) if fin_s else None, 'N_del_texto': n_de_texto(fin_s['h']) if fin_s else None, 'esperado': n})
        rz = r'(Tarjeta chica|Préstamo) (?:queda en cero en|reaches zero in) (.+?)(?=\s*₡|\s+Podés|\s+You can|$)'
        mz = re.search(rz, d5['todo'])
        zero_nom, zero_txt = (mz.group(1), mz.group(2)) if mz else (None, None)
        n_zero = n_de_fecha(zero_txt or '', lang)
        esp_zero = P['fin']['a' if zero_nom == 'Tarjeta chica' else 'b'] - 1 if zero_nom else None
        ok(R, f'{tg}_p5_cero', n_zero is not None and n_zero == esp_zero == min(nA, nB) , {'visto': zero_txt, 'deuda': zero_nom, 'N': n_zero, 'esperado': esp_zero, 'la_que_cae_primero': min(nA, nB), 'texto': d5['todo'][-420:]})
        if p4_sale:
            n4 = n_de_texto(m4)
            ok(R, f'{tg}_p4_igual_a_la_fecha_del_p5', n4 is not None and n4 == n_zero and zero_nom == 'Tarjeta chica', {'N_p4': n4, 'N_fecha_p5': n_zero})
    # --- Progreso (página nueva: Armá tu plan no deja ver las pestañas)
    pg2 = await N.abrir(e, W, 844, caso=tg + '-prog')
    tl, cmp_ = await leer_progreso(pg2)
    por_nombre = {x['name']: x for x in tl}
    for nom, nn in (('Tarjeta chica', nA), ('Préstamo', nB)):
        x = por_nombre.get(nom)
        esp = en_lista(nn, lang)
        ok(R, f'{tg}_lista_{"a" if nom[0] == "T" else "b"}',
           x is not None and x['en'] == esp and n_de_fecha(x['mo'], lang, True) == nn and n_de_texto(x['en']) == nn,
           {'visto': x, 'esperado': esp, 'N_de_la_fecha': n_de_fecha(x['mo'], lang, True) if x else None, 'N_modelo': nn})
    ult = max((n_de_texto(x['en']) or 0) for x in tl) if tl else None
    if kind != 'ends':
        ok(R, f'{tg}_tus_intereses_hay', cmp_ is not None and len(cmp_) == 2, cmp_)
        if cmp_ and len(cmp_) == 2:
            pl, mi = cmp_
            pre = 'terminás ' if lang == 'es' else 'you finish '
            ok(R, f'{tg}_int_plan', pl['sub'] == pre + en_lista(n, lang), {'visto': pl, 'esperado': pre + en_lista(n, lang)})
            ok(R, f'{tg}_int_min', mi['sub'] == pre + en_lista(sm - 1, lang), {'visto': mi, 'esperado': pre + en_lista(sm - 1, lang), 'meses_solo_min': sm})
            ok(R, f'{tg}_int_igual_a_tu_lista', n_de_texto(pl['sub']) == ult == n, {'int_plan': n_de_texto(pl['sub']), 'tu_lista_la_ultima': ult, 'N': n})
    R['v_resumen'] = {'deudas': R.get('v_deudas_n'), 'p2': nd, 'p5': R.get('v_p5_n'),
                      'tus_intereses_plan': n_de_texto(cmp_[0]['sub']) if cmp_ else None,
                      'tus_intereses_min': n_de_texto(cmp_[1]['sub']) if cmp_ else None, 'tu_lista': [x['en'] for x in tl], 'esperado_N': n}


# ---------------------------------------------------------------- tres estados de la Revisión xhigh de 6bl.3 (10 nov): F1, F2 y el plan de 1 mes igual al mínimo
def _pago(i, d, date, tot, it, **k):
    return dict({'id': i, 'debt': d, 'date': date, 'total': tot, 'interest': it, 'ins': 0}, **k)


def _con_reloj(reloj, anio_mes):
    """el reloj fijo de _k063cifras (es una variable del módulo: Nav.abrir la lee al abrir) y el «hoy» de estas cuentas."""
    global HOY
    K.RELOJ = reloj
    HOY = anio_mes


async def libre(N, R, tg, reloj, hoy_am, deudas_guardadas, budget, pagos, lang='es', tema='light', W=390, que=''):
    """Un estado escrito a mano, con su reloj. Lee las mismas pantallas que `un_caso` y exige que todas digan el mismo N y que sea el mes de su fecha
    menos este mes. Las deudas son las guardadas hoy; la base del mes (F1) = saldo de hoy + el capital de los pagos normales de este mes."""
    viejo = (K.RELOJ, HOY)
    _con_reloj(reloj, hoy_am)
    try:
        mes = reloj[:7]
        cap = {}
        for p in pagos:
            if p['date'].startswith(mes) and not p.get('extra') and not p.get('pre'):
                cap[p['debt']] = cap.get(p['debt'], 0) + max(0, p['total'] - p['interest'] - p.get('ins', 0))
        base = [dict(d, balance=round(d['balance'] + cap.get(d['id'], 0), 2)) for d in deudas_guardadas]
        P = plan(base, budget, 'snowball')
        e = estado(deudas_guardadas, budget, lang=lang, tema=tema)
        e['payments'] = pagos
        ok(R, f'{tg}_premisa', P['ok'], P)
        n = P['meses'] - 1
        nA = P['fin']['a'] - 1
        R['v_diseno'] = {'hoy': reloj, 'base_del_mes': [d['balance'] for d in base], 'plan_meses': P['meses'], 'N_modelo': n, 'N_de_A': nA, 'cuando_cae_cada_una': P['fin']}
        pg = await N.abrir(e, W, 844, caso=tg)
        pc = await leer_deudas(pg)
        mm = re.search(r'(Terminás todo[^.]*\.|Everything is paid[^.]*\.)', pc or '')
        nd = n_de_texto(norm(mm.group(1))) if mm else None
        R['v_deudas_n'] = nd
        st, why = await leer_p4(pg)
        mw = re.search(r'la ves en cero (.+?)\.' if lang == 'es' else r'you see it at zero (.+?)\.', norm(why))
        n4 = n_de_texto(mw.group(1)) if mw else None
        st5, d5 = await leer_p5(pg)
        fin_s = next((x for x in d5['stats'] if x['k'] in ('Terminás', 'You finish')), None)
        n5 = n_de_texto(fin_s['h']) if fin_s else None
        n5f = n_de_fecha(fin_s['v'], lang, corta=True) if fin_s else None
        mz = re.search(r'(Tarjeta|Préstamo) (?:queda en cero en|reaches zero in) (.+?)(?=\s*₡|\s+Podés|\s+You can|$)', d5['todo'])
        nz = n_de_fecha(mz.group(2), lang) if mz else None
        pg2 = await N.abrir(e, W, 844, caso=tg + '-prog')
        tl, cmp_ = await leer_progreso(pg2)
        tlN = {x['name']: (n_de_texto(x['en']), n_de_fecha(x['mo'], lang, True)) for x in tl}
        R['v_pantallas'] = {'deudas': nd, 'p4': n4, 'p5_hint': n5, 'p5_fecha': n5f, 'p5_cero': [mz.group(1), nz] if mz else None, 'tu_lista': tlN,
                            'tus_intereses': [n_de_texto(x['sub']) for x in cmp_] if cmp_ else None, 'p4_texto': norm(why)}
        if que == 'p4':
            # F1: el N del paso 4 es el mes en que el paso 5 dice que esa deuda queda en cero, menos este mes; y Tu lista dice lo mismo de esa deuda
            ok(R, f'{tg}_p4_hay', n4 is not None and mz is not None and mz.group(1) == 'Tarjeta', {'p4': norm(why), 'p5': d5['todo'][-300:]})
            ok(R, f'{tg}_p4_igual_al_cero_del_p5', n4 == nz, {'p4': n4, 'p5_cero': nz})
            ok(R, f'{tg}_p4_igual_a_tu_lista', n4 == tlN.get('Tarjeta', (None,))[0] == tlN.get('Tarjeta', (None, None))[1], {'p4': n4, 'tu_lista': tlN.get('Tarjeta')})
            ok(R, f'{tg}_p4_igual_al_modelo', n4 == nA, {'p4': n4, 'modelo': nA})
        elif que == 'huerfano':
            # F2: tu plan es el mínimo: «Con tu plan» y «Solo el mínimo» son el mismo plan y dicen lo mismo; y lo mismo que Deudas, el paso 5 y Tu lista
            ints = [n_de_texto(x['sub']) for x in cmp_] if cmp_ else []
            ok(R, f'{tg}_tus_intereses_hay', len(ints) == 2, cmp_)
            ok(R, f'{tg}_plan_igual_al_minimo', len(ints) == 2 and ints[0] == ints[1], {'con_tu_plan': ints[:1], 'solo_el_minimo': ints[1:]})
            ok(R, f'{tg}_tus_intereses_igual_a_deudas_y_p5_y_tu_lista', len(ints) == 2 and ints[0] == nd == n5 == n5f == tlN['Tarjeta'][0] == tlN['Tarjeta'][1],
               {'tus_intereses': ints, 'deudas': nd, 'p5': [n5, n5f], 'tu_lista': tlN['Tarjeta']})
        elif que == 'f2b':
            # F2b (Revisión 10 nov, att_A): un pago de este mes a una deuda borrada, asignado a Tarjeta; Chica sin pago. Con la asignación la fecha va por el
            # camino viejo (planEndQ → planEnd, corrimiento 1 por Tarjeta). «Solo el mínimo» = el mes en que Chica queda en cero con solo su mínimo, menos este
            # mes: no se le suma el corrimiento de otra deuda (Chica no pagó este mes). Chica sola con ₡2,000 al 12 %: 29 meses, marzo de 2029, N = 28
            ints = [n_de_texto(x['sub']) for x in cmp_] if cmp_ else []
            nmin = solo_min(base) - 1
            ok(R, f'{tg}_premisa_28', nmin == 28 and n_de_fecha(fecha_larga(28, lang), lang) == 28, {'solo_min_meses': nmin + 1, 'fecha': fecha_larga(28, lang)})
            ok(R, f'{tg}_tus_intereses_hay', len(ints) == 2, cmp_)
            ok(R, f'{tg}_solo_el_minimo_N28', len(ints) == 2 and ints[1] == nmin, {'tus_intereses': ints, 'esperado': nmin})
            txt = norm(cmp_[1]['sub']) if cmp_ and len(cmp_) > 1 else ''
            ok(R, f'{tg}_dice_2_anios_4_meses', ('2 años y 4 meses' if lang == 'es' else '2 years and 4 months') in txt, txt)
        elif que == 'same':
            # plan de 1 mes igual al mínimo: «Hoy pagás lo mismo que con solo el mínimo» sale (mA = 1 > 0) y los dos dicen «en 1 mes»
            ints = [n_de_texto(x['sub']) for x in cmp_] if cmp_ else []
            ok(R, f'{tg}_n_modelo_1', n == 1, n)
            ok(R, f'{tg}_dicen_en_1_mes', ints == [1, 1] and nd == 1 and n5 == 1, {'tus_intereses': ints, 'deudas': nd, 'p5': n5})
            hoja = await pg2.evaluate("()=>{const s=document.getElementById('sheet');return s?s.innerText.replace(/\\s+/g,' '):''}")
            frase = 'Hoy pagás lo mismo' if lang == 'es' else 'Right now you pay the same as the minimum only'
            ok(R, f'{tg}_sale_hoy_pagas_lo_mismo', frase in hoja, hoja[:400])
    finally:
        K.RELOJ, globals()['HOY'] = viejo


def _hace_libre(args):
    async def f(N, R):
        await libre(N, R, *args[0], **args[1])
    return f


F1 = ('p4_pagada_grande', '2026-11-20T10:00:00-06:00', 2026 * 12 + 10,
      [deuda('a', 'Tarjeta', 241500, 10000, 10, apr=12), deuda('b', 'Préstamo', 800000, 30000, 25, type='loan', apr=36)], 45000,
      [_pago('p1', 'a', '2026-11-10', 10000, 2500), _pago('p0', 'b', '2026-10-05', 30000, 24000)])
F2 = ('huerfano', '2026-11-20T10:00:00-06:00', 2026 * 12 + 10, [deuda('a', 'Tarjeta', 289000, 20000, 10, apr=36)], 20000,
      [_pago('p1', 'a', '2026-11-10', 20000, 9000), _pago('p2', 'x', '2026-11-12', 50000, 0, pre=True, name='Vieja')])
F4 = ('att_A', '2026-11-20T10:00:00-06:00', 2026 * 12 + 10,
      [deuda('a', 'Tarjeta', 300000, 30000, 10, apr=24), deuda('b', 'Chica', 50000, 2000, 25, apr=12)], 50000,
      [_pago('p9', 'x', '2026-11-12', 30000, 0, pre=True, name='Vieja', to='a')])
F3 = ('same_1_mes', '2026-11-05T10:00:00-06:00', 2026 * 12 + 10, [deuda('a', 'Tarjeta', 35000, 20000, 10, apr=36)], 20000,
      [_pago('p0', 'a', '2026-10-05', 20000, 900)])
LIBRES = [('p4_pagada_grande_es', (F1, {'que': 'p4'})), ('p4_pagada_grande_en', (F1, {'que': 'p4', 'lang': 'en', 'tema': 'dark', 'W': 360})),
          ('huerfano_es', (F2, {'que': 'huerfano'})), ('huerfano_en', (F2, {'que': 'huerfano', 'lang': 'en', 'W': 360})),
          ('f2b_att_A_es', (F4, {'que': 'f2b'})), ('f2b_att_A_en', (F4, {'que': 'f2b', 'lang': 'en', 'tema': 'dark', 'W': 360})),
          ('same_1_mes_es', (F3, {'que': 'same'})), ('same_1_mes_en', (F3, {'que': 'same', 'lang': 'en', 'tema': 'dark'}))]


def _hace(args):
    async def f(N, R):
        await un_caso(N, R, *args)
    return f


async def control(N, R):
    """las cuentas de fechas a mano (sin navegador): hoy es oct 2026; N = 21 → jul. 2028; tlIn(21) = 1 año y 9 meses; y el motor propio en un caso de 2 meses."""
    ok(R, 'fecha_corta', fecha_corta(21, 'es') == 'jul. 2028' and fecha_corta(0, 'en') == 'Oct 2026' and fecha_corta(2, 'es') == 'dic. 2026', None)
    ok(R, 'n_de_fecha', n_de_fecha('jul. 2028', 'es', True) == 21 and n_de_fecha('octubre de 2026', 'es') == 0 and n_de_fecha('December 2026', 'en') == 2, None)
    ok(R, 'textos', en_lista(21, 'es') == 'en 1 año y 9 meses' and en_lista(12, 'en') == 'in 1 year' and en_lista(1, 'es') == 'en 1 mes'
       and n_de_texto('en 1 año y 9 meses') == 21 and n_de_texto('in 1 year') == 12, None)
    P = plan([deuda('x', 'X', 100000, 1000, 1, apr=12)], 60000, 'snowball')
    ok(R, 'motor', P['ok'] and P['meses'] == 2, P)


# id: (M, paga el mes, idioma, tema, ancho, tipo)
CASOS_M = {
    'n0_sin_es': (1, False, 'es', 'light', 390), 'n0_con_en': (1, True, 'en', 'dark', 360),
    'n1_sin_en': (2, False, 'en', 'light', 390), 'n1_con_es': (2, True, 'es', 'dark', 320),
    'n12_sin_es': (13, False, 'es', 'light', 390), 'n12_con_en': (13, True, 'en', 'light', 390),
    'n13_sin_en': (14, False, 'en', 'dark', 360), 'n13_con_es': (14, True, 'es', 'light', 390),
    'n21_sin_es': (22, False, 'es', 'light', 390), 'n21_con_es': (22, True, 'es', 'dark', 360),
    'n21_sin_en': (22, False, 'en', 'light', 390), 'n21_con_en': (22, True, 'en', 'light', 320),
    # la primera deuda queda en cero este mes (N = 0) y el mes que viene (N = 1) mientras el plan sigue 22 meses (pasos 4 y 5, Tu lista)
    'a0_sin_es': (22, False, 'es', 'light', 390, 'a0'), 'a0_con_en': (22, True, 'en', 'dark', 390, 'a0'),
    'a1_sin_en': (22, False, 'en', 'light', 390, 'a1'), 'a1_con_es': (22, True, 'es', 'light', 390, 'a1'),
    # los mínimos solos no terminan: la nota del paso 2 es «Con eso terminás …» (wz2_ends)
    'ends32_sin_es': (33, False, 'es', 'light', 390, 'ends'), 'ends32_con_en': (33, True, 'en', 'light', 390, 'ends'),
}
CASOS = [('control', control)] + [(k, _hace((k,) + v)) for k, v in CASOS_M.items()] + [(k, _hace_libre((a[0], a[1]))) for k, a in LIBRES]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'meses'))
