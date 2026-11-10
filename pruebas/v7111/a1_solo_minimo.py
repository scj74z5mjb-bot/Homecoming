"""v7111/a1_solo_minimo.py · spec 6bj.1 (A1 de la Revisión xhigh de la v7.111): «Solo el mínimo» no cuenta dos veces el pago de este mes.

Regla 12: la escribe un agente que no hizo el arreglo, desde el texto de 6bj.1 y 6bf.2. El número esperado de «Solo el mínimo» sale de una cuenta
aparte (abajo, `solo_minimo_base`) con la referencia `pruebas/v7106intereses_ref.py` para los meses siguientes; no se copia `minVsPlan`.

La regla (6bf.2 «La base de los dos» + 6bj.1):
  · la base del mes es el saldo con que empezó el mes: saldo de hoy + lo que los pagos de este mes bajaron (total − intereses − póliza − red);
  · lo de «Me cayó plata extra» y lo pagado de más este mes no vuelven a la base;
  · con base corta (la plata del mes no cubre los mínimos de la base), lo pagado de más es lo pagado (al céntimo) menos el mínimo de la deuda
    (`dueMin` de la base: el mínimo, sin pasar de lo que se debe, hacia arriba al colón);
  · «solo el mínimo» paga desde esa base el mínimo de cada deuda (`d.min`, con céntimos) también este mes, con el interés de este mes igual al
    de tu plan, deuda por deuda (lo anotado; esta prueba usa estados donde lo anotado no es menor que lo estimado, para no depender de cómo se
    lee «lo anotado más lo que falta»).
  Esta cuenta solo vale cuando el pago del mes no pasa de los mínimos de la base (no hay «lo de más» del plan que repartir): es el caso de 6bj.1.

Casos (reloj fijo en el día de cada uno):
  k558      el estado k558 de la Revisión (10 oct 2026; /mnt/project-files/revision/v7111-revision-xhigh-2026-11-06-guiones/tarjeta_estados.json.gz,
            k=558): dos préstamos con póliza, presupuesto ₡182,404 = mínimos de la base − ₡1, el préstamo 1 ya pagó su cuota (₡109,804).
            «Solo el mínimo» = la referencia (₡4,946 en 2 meses del plan = «en 1 mes» de calendario, v7.113 · 6bl.3: la referencia cuenta meses del plan y la prueba los pasa a calendario con V.cal); no termina antes ni cuesta menos que tu plan; sale int_same, sin ahorro
  k558_nov  los mismos números el 6 nov 2026 (el pago el 5 nov), con nombres propios: lo mismo
  k291      el estado k291 de la Revisión (31 ene 2027, k=291): una tarjeta, tu plan es solo el mínimo y un pago de ₡37,783.50 hoy: sale int_same
            (el número exacto no se juzga: ahí lo anotado, ₡22,705, es menor que lo estimado, ₡22,705.19)
Cada caso en ES y EN. Falla con b672fa5b (k558: «Solo el mínimo» ₡4,092 en 1 mes; k291: ₡417,428 contra ₡417,429) y pasa con 7c4a9da3.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7111/a1_solo_minimo.py [ruta/index.html]     (o A1_HTML=…; por defecto ../app/index.html)
Imprime un JSON por caso y un resumen; termina con assert. Solo Chromium; no comprobado en iPhone.
"""
import asyncio, copy, json, math, os, sys, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import v7106test as V  # noqa: E402  (estados, cargar, ir, leer la hoja de 6bf.6)
import v7101test as T  # noqa: E402
from v7101test import ok, async_playwright  # noqa: E402
import v7106intereses_ref as REF  # noqa: E402

_h = os.environ.get('A1_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(T.REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)

# ---------------------------------------------------------------- estados (k558 y k291 copiados del archivo de la Revisión, solo los datos)
K558 = {'hoy': '2026-10-10', 'budget': 182404, 'method': 'avalanche',
        'debts': [{'type': 'loan', 'balance': 56885.92, 'min': 109803.6, 'apr': 18, 'ins': 21838.6, 'id': 'd1', 'onb': False, 'name': 'loan 1', 'due': 7},
                  {'type': 'loan', 'balance': 64192, 'min': 148081.28, 'apr': 36.48, 'ins': 6457.16, 'id': 'd2', 'onb': False, 'name': 'loan 2', 'due': 3}],
        'payments': [{'id': 'f558', 'debt': 'd1', 'date': '2027-01-20', 'total': 10000, 'interest': 2222, 'ins': 0},
                     {'id': 'xdkg5t6', 'debt': 'd1', 'date': '2026-10-10', 'total': 109804, 'interest': 2141, 'ins': 21838.6}]}
K558_NOV = {'hoy': '2026-11-06', 'budget': 182404, 'method': 'avalanche',
            'debts': [dict(K558['debts'][0], name='Préstamo del carro'), dict(K558['debts'][1], name='Préstamo Coopeande')],
            'payments': [{'id': 'n1', 'debt': 'd1', 'date': '2026-11-05', 'total': 109804, 'interest': 2141, 'ins': 21838.6}]}
K291 = {'hoy': '2027-01-31', 'budget': 37783, 'method': 'avalanche',
        'debts': [{'type': 'card', 'balance': 741761.6, 'min': 37783, 'apr': 36, 'id': 'd1', 'onb': False, 'name': 'card 1', 'due': 31, 'ins': 0}],
        'payments': [{'id': 'f291', 'debt': 'd1', 'date': '2028-01-20', 'total': 10000, 'interest': 2222, 'ins': 0},
                     {'id': 'wqjuclf', 'debt': 'd1', 'date': '2027-01-31', 'total': 37783.5, 'interest': 22705, 'ins': 0}]}
CASOS = {'k558': (K558, True), 'k558_nov': (K558_NOV, True), 'k291': (K291, False)}   # (estado, el número exacto se juzga)


def c2(x):
    return REF.to_c(x)


def solo_minimo_base(c):
    """«Solo el mínimo» desde la base del mes con 6bj.1. Devuelve (intereses mostrados, meses, detalle). Solo para pago del mes ≤ mínimos de la base."""
    ym = c['hoy'][:7]
    det = []
    base = []
    for d in c['debts']:
        ps = [p for p in c['payments'] if p['debt'] == d['id'] and str(p['date']).startswith(ym)]
        cap = sum(p['total'] - p.get('interest', 0) - p.get('ins', 0) - p.get('red', 0) for p in ps)
        e0 = round(d['balance'] + cap, 2)
        reg = [p for p in ps if not p.get('extra')]
        ext = sum(p['total'] for p in ps if p.get('extra'))
        est = e0 * d['apr'] / 1200 if d['type'] != 'cuotas' else 0
        anot = sum(p.get('interest', 0) for p in reg)
        it = anot if reg else est
        # dueMin de la base: el mínimo, sin pasar de lo que se debe este mes (saldo + interés + póliza), hacia arriba al colón
        due = math.ceil(round(min(d['min'], e0 + it + d.get('ins', 0)), 2) - 1e-9)
        pagado = sum(c2(p['total']) for p in reg) / 100                       # al céntimo (6bj.1)
        over = max(0, round(pagado - due, 2)) if reg else 0
        base.append({'d': d, 'E': round(e0 - ext - over, 2), 'it': it, 'reg': bool(reg), 'due': due, 'over': over, 'anot_ge_est': anot >= est - 1e-9})
    mins = sum(b['due'] for b in base if b['E'] > .005)
    tot = 0; meses = 0
    for b in base:
        d = b['d']
        if b['E'] <= .005:
            continue
        it = REF.cents(b['it']); b1 = REF.cents(b['E'] + it)
        pot = REF.cents(d['min'] - min(d.get('ins', 0), d['min'])); b1 = REF.cents(b1 - min(b1, pot))
        if b1 <= .005:
            tot += c2(it); meses = max(meses, 1)
            det.append({'deuda': d['name'], 'base': b['E'], 'mes1': it, 'meses': 1}); continue
        okk, n, I = REF.solo_minimo_una(dict(d, balance=b1), d['min'])
        assert okk, d
        tot += c2(it) + c2(I); meses = max(meses, 1 + n)
        det.append({'deuda': d['name'], 'base': b['E'], 'mes1': it, 'despues': I, 'meses': 1 + n, 'over': b['over'], 'due': b['due']})
    return REF.show(tot), meses, {'mins_base': mins, 'corta': c['budget'] < mins, 'deudas': det,
                                  'anotado_no_menor': all(b['anot_ge_est'] for b in base if b['reg'])}


def estado(c, lang):
    e = V.base(lang)
    e['debts'] = copy.deepcopy(c['debts']); e['payments'] = copy.deepcopy(c['payments'])
    e['budget'] = c['budget']; e['method'] = c['method']
    return e


async def main():
    assert os.path.isfile(HTML), HTML
    base_url = T.servir_html(HTML)
    resumen, fallan = {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME) if T.CHROME else await p.chromium.launch()
        S = T.Sesion(b, base_url, base_url)
        try:
            for cid, (c, exacto) in CASOS.items():
                R = {'caso': cid}
                try:
                    Bref, mBref, det = solo_minimo_base(c)
                    R['info_referencia'] = {'B': Bref, 'mB': mBref, **det}
                    if exacto:
                        ok(R, 'estado_de_6bj1_base_corta', det['corta'] and det['anotado_no_menor'], det)
                    else:   # k291: el caso de céntimos de 6bj.1 (lo pagado al céntimo), con la plata del mes igual a los mínimos
                        ok(R, 'estado_de_6bj1_centimos', any(round(p['total'] % 1, 2) == .5 for p in c['payments'] if p['date'].startswith(c['hoy'][:7]))
                           and c['budget'] == det['mins_base'], det)
                    T.RELOJ = c['hoy'] + 'T12:00:00-06:00'
                    for lang in ('es', 'en'):
                        pg = await S.pagina('vacio', W=440, H=956, lang=lang, caso=cid)
                        Dc = await V.dic(pg, lang)
                        await V.cargar(pg, estado(c, lang)); await V.ir(pg, 'progress')
                        if not await pg.evaluate(V.ABRIR, V.q(V.CARD[lang]['see'])):
                            ok(R, f'abre_la_hoja_{lang}', False); await S.cerrar(); continue
                        await pg.wait_for_timeout(450)
                        h = await pg.evaluate(V.LEER, V.sec_de(lang))
                        rp, rm, sb, linea, frase = V.seccion(h, lang)
                        mA = V.meses_de(Dc, linea.get(V.sx(lang, 'int_plan'))); mB = V.meses_de(Dc, linea.get(V.sx(lang, 'int_min')))
                        vis = {'plan': rp, 'min': rm, 'mA': mA, 'mB': mB, 'ahorro': sb[0]['t'] if sb else None, 'int_same': frase,
                               'cmp': [x for x in await pg.evaluate("()=>{const c=document.getElementById('intCmp');return c?[__V.N(c.innerText)]:[]}")]}
                        R[f'info_visto_{lang}'] = vis
                        ok(R, f'solo_el_minimo_no_termina_antes_ni_cuesta_menos_{lang}', rp is not None and rm is not None and mA is not None and mB is not None
                           and rm >= rp and mB >= mA, vis)
                        ok(R, f'sale_int_same_sin_ahorro_{lang}', frase and not sb and rp == rm, vis)
                        if exacto:
                            ok(R, f'solo_el_minimo_igual_a_la_referencia_{lang}', rm == Bref and mB == V.cal(mBref), {'visto': [rm, mB], 'ref': [Bref, mBref]})
                        await S.cerrar()
                except Exception as ex:
                    R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-800:]
                    await S.cerrar()
                pasa = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
                R['pasa'] = pasa
                print(json.dumps(R, ensure_ascii=False, default=str)); sys.stdout.flush()
                resumen[cid] = 'pasa' if pasa else 'falla'
                if not pasa:
                    fallan.append(cid)
            R = {'caso': 'consola'}
            ok(R, 'sin_errores', not T.ERRS, T.ERRS[:6]); print(json.dumps(R, ensure_ascii=False))
            if T.ERRS:
                fallan.append('consola')
        finally:
            await S.cerrar(); await b.close()
    print(json.dumps({'resumen': 'v7111/a1_solo_minimo', 'html': HTML, 'letra': T.LETRA, 'casos': resumen, 'fallan': fallan}, ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
