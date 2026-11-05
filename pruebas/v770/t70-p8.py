"""t70-p8 · spec 6q.9 b (P8 A; B1 de la revisión de la v7.65.1): el margen de medio céntimo en los escalones del ahorro.

Un escalón de N meses está cumplido si S.fund.balance ≥ N × lo básico − 0,005. Caso del spec: ₡30,321.12 de ahorro y ₡10,107.04 de lo básico →
el sticker «Tres meses» se gana, la tira no dice «faltan ₡1» y «Siguiente paso» dice su frase (sav_goal_done). Bordes: 1, 2 y 3 meses con
0,004 de menos (cumplido) y 0,006 de menos (no: «faltan ₡1»). Se lee done() y prog() de ACH, achMissText y savNext, y la hoja «Siguiente paso».
**Cambia cuándo se gana un sticker: va a una ronda corta de Revisión aparte (spec 6q.9 b). Esta prueba la escribió quien construye.**
Falla con la v7.66 (ab39654): con 30,321.12 / 10,107.04, fundMonths() da 2.9999999999999996, el sticker no se gana y la tira dice «faltan ₡1».
Mutantes: m39 (el sticker sin margen), m40 (la tira sin margen), m41 (savNext sin margen).
"""
import datetime, json
from _v770 import solo_este, est_pro, poner, reloj_de, M

H = datetime.date(2026, 10, 20)
E = 10107.04
LEE = r"""(st)=>{S=Object.assign(sample(),JSON.parse(st));const r={};for(const n of [1,2,3]){const a=ACH.find(x=>x.id==='fund'+n);
  r['f'+n]={done:!!a.done(),prog:a.prog(),miss:achMissText(Object.assign({},a,{ok:false}),null)};}
  const v=savNext();r.sav={key:v.key,line:v.line.replace(/<[^>]+>/g,''),done:v.done};r.m1=money(1);return r;}"""


def est(bal):
    return est_pro([], on=False, essentials=E, salary=900000, fund={'balance': bal, 'monthly': 5000, 'log': []})


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
    await poner(pg, est(30321.12))
    a = await pg.evaluate(LEE, json.dumps(est(30321.12)))
    R['info_spec'] = a
    R['ok_spec_sticker'] = a['f3']['done'] and a['f3']['prog'][0] == 3
    R['ok_spec_tira'] = a['f3']['miss'] == '' and a['f1']['miss'] == '' and a['f2']['miss'] == ''
    R['ok_spec_siguiente'] = a['sav']['key'] == 'goal_done' and a['sav']['line'] != ''
    m1 = a['m1']
    for n in (1, 2, 3):
        si = await pg.evaluate(LEE, json.dumps(est(round(n * E - 0.004, 3))))
        no = await pg.evaluate(LEE, json.dumps(est(round(n * E - 0.006, 3))))
        R[f'info_{n}'] = {'si': si[f'f{n}'], 'no': no[f'f{n}']}
        R[f'ok_{n}_si'] = si[f'f{n}']['done'] and si[f'f{n}']['miss'] == ''
        R[f'ok_{n}_no'] = (not no[f'f{n}']['done']) and m1 in no[f'f{n}']['miss']
    no3 = await pg.evaluate(LEE, json.dumps(est(round(3 * E - 0.006, 3))))
    R['ok_siguiente_no'] = no3['sav']['key'] == 'goal_3' and m1 in no3['sav']['line']
    # la hoja «Siguiente paso» de verdad, con el caso del spec
    await pg.evaluate("(st)=>{S=Object.assign(sample(),JSON.parse(st));shSavNext();}", json.dumps(est(30321.12)))
    await pg.wait_for_timeout(600)
    txt = await pg.evaluate("()=>document.getElementById('sheet').innerText")
    # desde la v7.66.2 (spec 6r.4 a) la hoja va en cajitas y desde la v7.101 (spec 6ba.9 1 a) en filas (#snRows .runway): con los tres meses, «Tenés hoy» y «Siguiente meta · 6 meses», sin «Te faltan»
    want = await pg.evaluate("()=>({h:t('goal_done'),hoy:t('fl_now'),meta:t('sn_next_goal'),falta:t('sn_miss'),caj:[...document.querySelectorAll('#snRows .runway')].map(e=>e.firstElementChild.firstChild.textContent.trim())})")
    R['info_hoja'] = {'texto': txt[:300], 'filas': want['caj']}
    R['ok_hoja'] = want['caj'] == [want['hoy'], want['meta']] and want['falta'] not in txt and want['h'] in txt
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-p8', caso)
