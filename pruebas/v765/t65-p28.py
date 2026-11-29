"""t65-p28 · (v7.82, spec 6w.8: la tira salió por la fila «Tus logros», P054; b, c y e ya no aplican y se comprueba que no hay tira) · spec 6n.6 a–f (P28; L32 12b y 13b; W13 «a»; 8f 14 A; maqueta O) [Revisión R3 y R4], con 65-Q21 y 65-Q22 (v7.65.1): lo que falta,
en Progreso.

  - a. El tarrito dice «Faltan {n} h para {name}.» y, con 1, «Falta 1 h para {name}.» ({n}: la meta que sigue − las horas en casa); ya no dice
    «Tu tarrito hacia…» ni «Cuando se llena, se celebra…». Con todas las horas ganadas no hay frase.
  - b–c. En la tira de stickers de Progreso, debajo del nombre de cada sticker que sigue, lo que falta (meta − lo que llevás, hacia arriba):
    al día «falta 1 mes» / «faltan {n} meses»; horas «falta 1 h» / «faltan {n} h» (con comas, 65-Q21); pagos extra «falta 1 pago» / «faltan {n} pagos».
  - d. Ahorro (1, 2 y 3 meses de lo básico): «faltan {amount}», con {amount} = Math.ceil(N × lo básico − ahorro); sin lo básico, sin línea. Con el
    mismo paso, el monto es el mismo de «Siguiente paso» en Tu plata (6n.5).
  - e. Sin línea: arranque, libre y sorpresas (y «Tu primer ahorro», que no tiene avance), los secretos, y el sticker que es la meta del tarrito.
  - f. El álbum sigue con «{have} de {need} h» (ach_prog_h).
Lo esperado sale de un modelo escrito aquí desde el spec, con el estado crudo: horas en casa = piso(Σ (total − intereses − pólizas) ÷ (salario ÷ horas));
metas de horas 8, 40, 173, 346, 519, 1,038 y 2,076; meses al día seguidos (todas las deudas con saldo con un pago que no es extra en ese mes, contando
hacia atrás desde el mes de hoy; el de hoy cuenta solo si está pagado); pagos extra anotados. Los textos nuevos se copian del spec (tabla T1); los
nombres de las metas (ms_*) y «{have} de {need} h» ya existían y se leen del diccionario.
Con 015aad1 falla: el tarrito dice «Tu tarrito hacia…» y la tira dice «{have} de {need}».
Mutantes que tiene que agarrar: Math.round en el ahorro; la línea también en el sticker del tarrito; «1 meses» en vez del singular.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, js, t, money, esperar, pago  # noqa: E402
import _v764  # noqa: E402
# K175 (29 nov): los logros salieron de la beta (spec 6v8.85 punto 6): «Las pruebas que miden la fila, el álbum o el aviso corren con true».
_v764.EXTRA_INIT.append('window.__v8Logros=true')

TX = {'es': {'jar': 'Faltan {n} h para {name}.', 'jar1': 'Falta 1 h para {name}.', 'mo': 'faltan {n} meses', 'mo1': 'falta 1 mes',
             'h': 'faltan {n} h', 'h1': 'falta 1 h', 'pay': 'faltan {n} pagos', 'pay1': 'falta 1 pago', 'amt': 'faltan {amount}',
             'viejo': ['Tu tarrito hacia', 'Cuando se llena']},
      'en': {'jar': '{n} h to go for {name}.', 'jar1': '1 h to go for {name}.', 'mo': '{n} months to go', 'mo1': '1 month to go',
             'h': '{n} h to go', 'h1': '1 h to go', 'pay': '{n} payments to go', 'pay1': '1 payment to go', 'amt': '{amount} to go',
             'viejo': ['Your jar toward', 'When it fills up']}}
MS = [8, 40, 173, 346, 519, 1038, 2076]
ONTIME = [1, 2, 3, 6, 12]
YM_HOY = '2026-10'


def horas(e):
    hr = e['salary'] / e['hours']
    return math.floor(sum(max(0, p['total'] - p.get('interest', 0) - p.get('ins', 0)) for p in e['payments']) / hr + 1e-9)


def al_dia(e):
    """Meses al día seguidos (6h), desde el estado crudo."""
    if not e['payments'] or not e['debts']:
        return 0
    def pagado(ym):
        ds = [d for d in e['debts'] if d['balance'] > 0 or any(p['debt'] == d['id'] for p in e['payments'])]
        return all(d['balance'] <= 0 or any(p['debt'] == d['id'] and not p.get('extra') and p['date'][:7] == ym for p in e['payments']) for d in ds)
    primero = min(p['date'][:7] for p in e['payments'])
    y, m = 2026, 10
    n = 1 if pagado(YM_HOY) else 0
    for _ in range(60):
        m -= 1
        if m == 0:
            m, y = 12, y - 1
        ym = f'{y}-{m:02d}'
        if ym < primero or not pagado(ym):
            break
        n += 1
    return n


def extras(e):
    return sum(1 for p in e['payments'] if p.get('extra'))


def lineas(e, lang):
    """{id del sticker: lo que falta, '' si no lleva, o None si ya está ganado} para los que tienen avance; y la frase del tarrito."""
    X = TX[lang]
    h, st, ex, ess, f = horas(e), al_dia(e), extras(e), e['essentials'], e['fund']['balance']
    sig = next((x for x in MS if x > h), None)
    out = {}
    for N in ONTIME:
        out[f'ontime{N}'] = None if st >= N else (X['mo1'] if N - st == 1 else X['mo'].replace('{n}', str(N - st)))
    for N in (1, 2, 3):
        if ess > 0 and f / ess >= N:
            out[f'fund{N}'] = None
        else:
            falta = math.ceil(N * ess - f) if ess > 0 else 0
            out[f'fund{N}'] = X['amt'].replace('{amount}', money(falta)) if ess > 0 and falta > 0 else ''
    for N, idk in ((1, 'extra1'), (5, 'extra5')):
        out[idk] = None if ex >= N else (X['pay1'] if N - min(N, ex) == 1 else X['pay'].replace('{n}', str(N - min(N, ex))))
    for M in MS:
        falta = M - min(M, h)
        out[f'h{M}'] = None if h >= M else ('' if M == sig else (X['h1'] if falta == 1 else X['h'].replace('{n}', f'{falta:,}')))
    return out, h, sig


def est(nombre):
    e = EST()
    if nombre == 'base':                 # 40,000 de capital: 7 h → la meta de 8, falta 1
        pass
    elif nombre == 'horas_20':           # un pago de 104,100 sin intereses: 20 h → la de 40
        e['payments'] = [pago('p9', 'b', '2026-09-15', 104100)]
    elif nombre == 'extras':             # dos pagos extra de 5,000: 9 h; extra1 ganado, a extra5 le faltan 3
        e['payments'] = e['payments'] + [dict(pago('x1', 'a', '2026-09-20', 5000), extra=True), dict(pago('x2', 'c', '2026-09-21', 5000), extra=True)]
    elif nombre == 'cuatro_extras':
        e['payments'] = e['payments'] + [dict(pago(f'x{i}', 'a', f'2026-09-2{i}', 1000), extra=True) for i in range(4)]
    elif nombre == 'al_dia':             # las tres pagadas en octubre: 1 mes al día (en setiembre la Visa no)
        e['payments'] = e['payments'] + [pago('q1', 'a', '2026-10-01', 15000, 5000), pago('q2', 'b', '2026-10-01', 40000, 15000), pago('q3', 'c', '2026-10-01', 8000, 3000)]
    elif nombre == 'basico_centimos':    # lo básico 333,333.33 y ahorro 0
        e['essentials'] = 333333.33; e['fund'] = {'balance': 0, 'monthly': 20000, 'log': []}
    elif nombre == 'sin_basico':
        e['essentials'] = 0
    elif nombre == 'todas_las_horas':    # 10,900,000 de capital: 2,095 h
        e['payments'] = [pago('p9', 'b', '2026-09-15', 10900000)]
        e['debts'][1]['balance'] = 9000000
    return e


CASOS = ['base', 'horas_20', 'extras', 'cuatro_extras', 'al_dia', 'basico_centimos', 'sin_basico', 'todas_las_horas']

LEER_JS = r"""
const jar=document.getElementById('jarHero');const tira=document.getElementById('stkTira');
const figs=tira?[...tira.querySelectorAll('figure')].map(f=>{const b=f.querySelector('[data-id]'),c=f.querySelector('figcaption'),s=c&&c.querySelector('span');
  return {id:b?b.dataset.id:null,linea:s?n(s.textContent):null,dentro:s?s.scrollWidth<=s.clientWidth+1:true}}):null;
return {jar:jar?n(jar.innerText):null,figs,desborda:desbordaPagina()}"""


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        X = TX[lang]
        for W, H, lista in ((390, 844, CASOS), (320, 568, ['base', 'basico_centimos'])):
            for nombre in lista:
                k = f'{lang}_{W}_{nombre}'
                e = est(nombre); e['lang'] = lang
                esp, h, sig = lineas(e, lang)
                R[f'info_{k}_modelo'] = {'horas': h, 'meta': sig, 'al_dia': al_dia(e), 'extras': extras(e), 'lineas': esp}
                ctx, pg, errs = await nueva(W, H, est=e)
                await a_pestana(pg, 'progress')
                d = await pg.evaluate(js(LEER_JS))
                R[f'info_{k}'] = d
                # v7.82 · spec 6w.8 (P054, Wilmer 30 oct 04:22:28Z): la tira se cambió por la fila «Tus logros»; b, c y e eran de la tira y salen.
                R[f'ok_control_{k}_tarrito'] = d['jar'] is not None
                R[f'ok_{k}_sin_tira_con_fila_tus_logros'] = not d['figs'] and await pg.evaluate("()=>!!document.querySelector('#view #stkCard [data-action=album]')&&!document.getElementById('stkTira')")
                if d['jar'] is not None:
                    if sig:
                        nm = await t(pg, f'ms_{sig}')
                        nm = nm[:1].lower() + nm[1:]   # v7.95 · spec 6ao: a media frase el nombre de la meta va con la primera letra en minúscula («para un mes de trabajo»)
                        frase = (X['jar1'] if sig - h == 1 else X['jar'].replace('{n}', f'{sig - h:,}')).replace('{name}', nm)
                        R[f'ok_{k}_tarrito_dice_lo_que_falta'] = frase in d['jar']
                    else:
                        R[f'ok_{k}_tarrito_sin_frase'] = (' h para ' if lang == 'es' else ' h to go for ') not in d['jar']
                    R[f'ok_{k}_tarrito_sin_lo_viejo'] = all(v not in d['jar'] for v in X['viejo'])
                if d['figs']:
                    stk_have, secret = await t(pg, 'stk_have'), await t(pg, 'ach_secret')
                    malos = []
                    for fg in d['figs']:
                        i = fg['id']
                        if i in esp:
                            want = stk_have if esp[i] is None else (esp[i] or None)
                            if fg['linea'] != want:
                                malos.append([i, fg['linea'], want])
                        elif fg['linea'] not in (None, stk_have):   # arranque, libre, sorpresas, fund0: nada, o «ya lo tenés»
                            malos.append([i, fg['linea'], 'sin línea'])
                        if not fg['dentro']:
                            malos.append([i, 'se corta'])
                    R[f'info_{k}_malos'] = malos
                    R[f'ok_{k}_tira_lo_que_falta'] = not malos
                    R[f'ok_control_{k}_26_stickers'] = len(d['figs']) == 26
                R[f'ok_{k}_sin_desborde'] = d['desborda'] is False
                if nombre == 'base' and W == 390:
                    # d: el mismo monto que «Siguiente paso» en Tu plata (el paso de un mes)
                    await a_pestana(pg, 'progress')  # v7.82 · spec 6w.7: «Siguiente paso» pasó a Progreso
                    # v7.111 · spec 6cb.2: «Siguiente paso» es una fila fina («Siguiente paso · faltan ₡12,308 ›»): el dato está en .val (antes, la línea .sub de
                    # la cajita, «faltan {amount} · {month}»); la fila no lleva el mes, así que se pide el texto exacto
                    sub = await pg.evaluate("()=>{const s=document.querySelector('#savNext .val');return s?s.textContent.replace(/[\\u00a0\\u202f]/g,' ').trim():null}")
                    R[f'info_{k}_siguiente_paso'] = sub
                    R[f'ok_{k}_ahorro_igual_que_siguiente_paso'] = sub == X['amt'].replace('{amount}', money(250000)) and esp['fund1'] == sub
                    # f: el álbum sigue con «{have} de {need} h»
                    await a_pestana(pg, 'progress')
                    await pg.click('#view [data-action=album]'); await esperar(pg, 700)
                    alb = await pg.evaluate("()=>{const s=document.getElementById('sheet');return s&&s.classList.contains('open')?s.innerText.replace(/[\\u00a0\\u202f]/g,' '):''}")
                    want = await t(pg, 'ach_prog_h', have='7', need='40')
                    R[f'ok_{k}_album_sigue_con_lo_que_llevas'] = bool(want) and want in alb
                R[f'errores_{k}'] = errs; await ctx.close()
    # el ahorro igual a 3 × lo básico (pedido de Revisión, 20 oct): lo básico 10,107.04 y 30,321.12 ahorrados. Solo info: qué dice la tira de
    # fund3 espera la respuesta de Wilmer a la P8 de la tanda PRO (hoy, por el redondeo de coma flotante, puede decir «faltan ₡1»)
    e = est('base'); e['essentials'] = 10107.04; e['fund'] = {'balance': 30321.12, 'monthly': 0, 'log': []}
    ctx, pg, errs = await nueva(390, 844, est=e)
    await a_pestana(pg, 'progress')
    d = await pg.evaluate(js(LEER_JS))
    R['info_tres_basicos_tira'] = [f for f in (d['figs'] or []) if f['id'] in ('fund1', 'fund2', 'fund3')]
    R['info_tres_basicos_app'] = await pg.evaluate("({fundMonths:typeof fundMonths==='function'?fundMonths():null,cociente:S.fund.balance/S.essentials,tres:3*S.essentials})")
    R['info_tres_basicos_sin_tira'] = not d['figs']  # v7.82 · 6w.8: sin tira; queda como información
    R['errores_tres_basicos'] = errs; await ctx.close()
    # K069: las claves ach_miss_* ya no existen; el control de inglés usa el texto vigente de Progreso, con espacio duro antes de «h»
    ctx, pg, errs = await nueva(320, 568, est=dict(est('base'), lang='en'))
    R['info_en_progreso'] = await pg.evaluate("({key:'ach_prog_h',value:I18N.en.ach_prog_h})")
    v = R['info_en_progreso']['value']
    R['ok_en_progreso_sin_corte'] = bool(v) and v.endswith('\u00a0h') and ' h' not in v
    R['errores_en_progreso'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p28', caso)
