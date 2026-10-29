"""t70-r01 · spec 6q.2 R1, R14 (archivos) y R16, al día con 6u.2 B3 (v7.80): qué es un gasto que cuenta; k ∈ los 5 id u otros; lo roto no cuenta y
no entra de un archivo; los gastos de la v7.70 se pasan al leer un archivo.

Casos fijos: un gasto bueno y uno por cada forma de romperlo (monto 0, negativo, con decimales, 10¹², texto, verdadero; fecha que no existe o mal
escrita; grupo desconocido, vacío o de la v7.70; src raro; id vacío o de 41; comercio que no es texto; «__proto__»). Se lee proList() y la suma lo gastado
del período (B5: Sg + O de bgState(), con los grupos guardados) y, por cleanPro (lo que hace okFile con un archivo), lo que entra, con los k de la v7.70
pasados a los nuevos (B3: com → comida, pas → pasajes, rec → casa, gus → gustos, '' → otros; otro k se descarta). proAdd escribe la fecha de hoy y un
gasto que vale. Y 300 al azar (semilla 7701) contra pro_ref.vale.
Cambios con 6u: B3 «g deja de usarse» (ya no se mira ni se escribe g); la suma sale de bgState() (antes proSpent); k con los nombres nuevos.
Falla con la v7.70.4: sus k son com, pas, rec, gus y '' (no hay bgState ni los k nuevos). Mutantes: m26 (acepta montos con decimales),
b01 (acepta cualquier k), b02 (cleanPro no pasa los k de la v7.70).
"""
import datetime, json, random
from _v770 import solo_este, est_pro, gasto, leer_con, M

D = datetime.date
H = D(2026, 10, 20)
BUENO = gasto(1, '2026-10-20', 6450, 'comida', 'SODA')
ROTOS = {
    'a0': {'a': 0}, 'a_neg': {'a': -5}, 'a_dec': {'a': 6.5}, 'a_1e12': {'a': 10 ** 12}, 'a_max': {'a': 10 ** 12 - 1}, 'a_txt': {'a': '6450'},
    'a_bool': {'a': True}, 'a_float_entero': {'a': 6450.0}, 'd_30feb': {'d': '2026-02-30'}, 'd_corta': {'d': '2026-2-3'}, 'd_num': {'d': 20261020},
    'k_raro': {'k': 'xx'}, 'k_none': {'k': None}, 'k_otros': {'k': 'otros'}, 'k_casa': {'k': 'casa'}, 'k_vacio': {'k': ''}, 'k_v770': {'k': 'com'},
    'k_mayus': {'k': 'Casa'}, 'src_raro': {'src': 'banco'}, 'src_buzon': {'src': 'buzon'}, 'id_vacio': {'id': ''},
    'id_41': {'id': 'x' * 41}, 'id_40': {'id': 'x' * 40}, 'm_num': {'m': 5}, 'm_none': {'m': None}, 'g_malo': {'g': 'zz'},
}
CLEAN = r"""(st)=>{const o=JSON.parse(st);cleanPro(o);return o.pro===undefined?'sin pro':o.pro;}"""
ADD = r"""()=>{S=Object.assign(sample(),{});delete S.pro;const x=proAdd(6450,'comida','SODA','pegado'),y=proAdd(3000,'otros','','mano'),z=proAdd(10,'gustos','X','pegado');
  return {x,y,z,ok:[proOk(x),proOk(y),proOk(z)],n:S.pro.g.length,on:S.pro.on,hoy:localISO()};}"""


def roto(i, cambio):
    x = dict(BUENO, id=f'g{i}')
    x.update(cambio)
    return x


def al_azar_obj(rng, i):
    x = dict(BUENO, id=f'g{i}', k=rng.choice(M.GRUPOS))
    for _ in range(rng.randint(0, 2)):
        c = rng.choice(['a', 'd', 'k', 'src', 'id', 'm', 'g'])
        x[c] = rng.choice({'a': [0, -1, 1, 2.5, 999999999999, 10 ** 12, '7', None, 1e15, 3.0],
                           'd': ['2026-10-20', '2026-13-01', '2026-10-1', '', None, '2024-02-29', '2025-02-29'],
                           'k': ['casa', 'comida', 'pasajes', 'familia', 'gustos', 'otros', 'com', 'pas', 'rec', 'gus', '', 'Comida', None, 'b'], 'src': ['pegado', 'mano', 'app', 'ejemplo', 'buzon', 'x', None],
                           'id': ['', 'a', 'y' * 40, 'y' * 41, 7], 'm': ['', 'SODA', None, 3, 'Ñ' * 70], 'g': ['b', 'q', 'x']}[c])
    return x


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844)
    g = [BUENO] + [roto(i + 2, c) for i, c in enumerate(ROTOS.values())]
    est = est_pro(g, grp='auto')
    app = await leer_con(pg, est, H)
    has = app['has']
    want = M.validos(est)
    R['info_list'] = {'app': app['list'], 'modelo': len(want)}
    R['ok_list'] = has and app['list'] == len(want)
    if has:
        por = await pg.evaluate("()=>proList().map(x=>x.id)")
        ids = [x['id'] for x in want]
        R['ok_cuales'] = por == ids
        oks = await pg.evaluate("()=>S.pro.g.map(proOk)")
        R['info_cuales'] = dict(zip(ROTOS, oks[1:]))
        R['ok_casos'] = R['info_cuales'] == {k: M.vale(roto(i + 2, c)) for i, (k, c) in enumerate(ROTOS.items())}
        R['ok_control_buenos'] = all(R['info_cuales'][k] for k in ('a_max', 'a_float_entero', 'src_buzon', 'id_40', 'm_none', 'g_malo', 'k_otros', 'k_casa'))
        # B3: los k de la v7.70 (com, '' …) y los que no son de los 6 no valen dentro de la app; solo se pasan al abrir o al leer un archivo
        R['ok_k_viejos_no_valen_adentro'] = not any(R['info_cuales'][k] for k in ('k_vacio', 'k_v770', 'k_mayus', 'k_raro', 'k_none'))
        # B5: lo gastado del período (L ≤ d ≤ hoy) = Sg + O de bgState(), con los grupos guardados (B0 cumplido)
        R['ok_hay_bgState'] = app['hb']
        bgs = app['bg'] or {}
        s_ = M.sumas(want, '2026-09-30', '2026-10-20')
        R['info_suma'] = {'app': {k: bgs.get(k) for k in ('ok', 'Sg', 'O')}, 'modelo': s_}
        R['ok_suma'] = app['hb'] and bgs['ok'] is True and bgs['Sg'] + bgs['O'] == sum(s_.values())
        # un archivo: cleanPro deja los que valen, con los k de la v7.70 pasados a los nuevos (B3) y el comercio hasta 60
        f = est_pro([dict(BUENO, g='q'), dict(BUENO, id='g9', m='Ñ' * 70, k='gus', g='b'), roto(10, {'a': 0}), dict(BUENO, id='g11', k='com'), dict(BUENO, id='g12', k='rec'),
                     dict(BUENO, id='g13', k='pas'), dict(BUENO, id='g14', k=''), dict(BUENO, id='g15', k='xx'), dict(BUENO, id='g16', k='casa')], q={'on': True, 'a': -3})
        c = await pg.evaluate(CLEAN, json.dumps(f))
        R['info_archivo'] = c
        R['ok_archivo'] = (isinstance(c, dict) and [x['id'] for x in c['g']] == ['g1', 'g9', 'g11', 'g12', 'g13', 'g14', 'g16']
                           and [x['k'] for x in c['g']] == ['comida', 'gustos', 'comida', 'casa', 'pasajes', 'otros', 'casa']
                           and len(c['g'][1]['m']) == 60 and c['q'] == {'on': True, 'a': 0} and c['on'] is True)
        c2 = await pg.evaluate(CLEAN, json.dumps({'pro': {'__proto__': {'on': True}, 'on': True}}))
        c3 = await pg.evaluate(CLEAN, json.dumps({'pro': [1, 2]}))
        R['ok_archivo_roto'] = c2 == 'sin pro' and c3 == 'sin pro'
        a = await pg.evaluate(ADD)
        R['info_add'] = a
        R['ok_add'] = (a['ok'] == [True, True, True] and [a['x']['k'], a['y']['k'], a['z']['k']] == ['comida', 'otros', 'gustos'] and a['n'] == 3 and a['on'] is False
                       and a['x']['d'] == a['hoy'] == H.isoformat() and a['x']['src'] == 'pegado' and a['y']['src'] == 'mano' and len({a['x']['id'], a['y']['id'], a['z']['id']}) == 3)
        rng = random.Random(7701)
        malos = []
        objs = [al_azar_obj(rng, i) for i in range(300)]
        e2 = est_pro(objs)
        got = await pg.evaluate("(st)=>{S=Object.assign(sample(),JSON.parse(st));return S.pro.g.map(proOk);}", json.dumps(e2))
        for o, gv in zip(objs, got):
            if gv != M.vale(o):
                malos.append({'obj': o, 'app': gv})
        R['info_azar'] = {'vistos': len(got), 'buenos': sum(got), 'malos': malos[:5]}
        R['ok_azar'] = len(got) == 300 and not malos and 0 < sum(got) < 300
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-r01', caso)
