"""Regla 7 en lo que se ve: con la app en inglés, ninguna palabra en español en las 4 pestañas y ~45 hojas (y al revés, nada en inglés con la app en español).
Estado lleno: PRO prendido con grupos y gastos, quincena, deudas (tarjeta, préstamo y cuotas), pagos, ahorro, gastos del año, aguinaldo. Los nombres que escribe la persona
se ponen como «Zz…» para no confundirlos."""
import json, re, sys
sys.path.insert(0, '/tmp/claude-0/p059/c')
from _base import *
from _comun import deuda, estado, pago
ES_W = re.compile(r"[áéíóúñ¿¡]|\b(de|del|el|la|los|las|tu|tus|que|con|para|por|una|mes|meses|pagá|anotá|hoy|deuda|deudas|gasto|gastos|ahorro|quincena|lo|básico|cada|hasta|más|ver|cambiar|año)\b", re.I)
EN_W = re.compile(r"\b(the|and|your|you|of|to|with|month|months|debt|debts|payday|savings|paid|due|until|see|change|year|left|spent)\b", re.I)
OK_ES = re.compile(r"Aguinaldo|aguinaldo|Riteve|colón|Español|CIC|SUGEF|MEIC|BCCR|marchamo|Homecoming|homecoming|SINPE|BN|BAC", re.I)
SHEETS = ["shSettings()", "shTotal()", "shPerDay()", "shYrList()", "shYearlyView('y1')", "shYearly('y1')", "shYearlyWhich('y1')", "shYearlyAgain('y1')", "shCuotas()",
          "shDebt('d1')", "shDebt('c1')", "shHist('d1')", "shPay('d1')", "shExtra()", "shFund('add')", "shFund('use')", "shFundLog()", "shSavNext()", "shWay()", "shAlbum()",
          "shStk(0)", "shEss()", "shIng(false)", "shIng(true)", "shBudget()", "shCurrency()", "shName()", "shInst()", "shCal()", "shPays()", "shWhatIf('extra')", "shWhatIf('job')",
          "shWhatIf('raise')", "shWhatIf('surprise')", "shMonth()", "shMore()", "shMove()", "shWhy()", "shQuin()", "shPro()", "shPaste()", "shHand('')", "shBgSplit()",
          "shBgGroup('comida')", "shBgList('comida')", "shBgList('otros')", "shBgColor('casa')", "shGasto('x1')", "shSetField('pay')", "shSetField('hours')", "shSync&&shSync()"]
def estado_lleno(lang):
    debts = [deuda('d1', 'Zzuno', 'tarjeta', 800000, 40000, 30), deuda('d2', 'Zzdos', 'prestamo', 1500000, 60000, 15, apr=24),
             deuda('c1', 'Zztres', 'cuotas', 75000, 25000, 31)]
    pays = [pago('p1', 'd1', '2026-11-01', 40000, 15000), pago('p2', 'd2', '2026-10-15', 60000, 30000)]
    e = estado(debts, payments=pays, lang=lang, payday=30, salary=1500000, essentials=800000, budget=150000,
               fund={'balance': 250000, 'monthly': 50000}, aguinaldo=1200000, aguiYear=2026,
               yearly=[{'id': 'y1', 'name': 'Zzcuatro', 'amount': 145000, 'month': 9, 'paid': '2026-10-05'}, {'id': 'y2', 'name': 'Zzcinco', 'amount': 120000, 'month': 12}])
    e['pro'] = {'on': True, 'g': V.gastos_de({'casa': 50000, 'comida': 40000, 'gustos': 99000}, '2026-11-01') + [V.gasto(9, '2026-10-31', 7000, 'otros', 'ZZCOMERCIO')],
                'q': {'on': True, 'a': 700000}, 'grp': V.grp_de({'casa': 300000, 'comida': 250000, 'pasajes': 100000, 'familia': 60000, 'gustos': 90000})}
    return e
async def main(b):
    res = {}
    for lang in ['en', 'es']:
        W = EN_W if lang == 'es' else ES_W
        ctx, pg, errs = await pagina(b, estado_lleno(lang), reloj='2026-11-02T10:00:00-06:00')
        textos = {}
        for tab in ['today', 'debts', 'savings', 'progress']:
            await V.ir(pg, tab); textos['tab:' + tab] = await pg.evaluate("document.getElementById('view').innerText")
        for h in SHEETS:
            try:
                await pg.evaluate(f"()=>{{try{{closeSheet(true)}}catch(e){{}};try{{setScr=null}}catch(e){{}};render(true);{h}}}"); await pg.wait_for_timeout(300)
                textos[h] = await pg.evaluate("(()=>{const s=document.getElementById('sheet');const o=s&&s.classList.contains('open')?s.innerText:'';return o||document.getElementById('view').innerText})()")
            except Exception as e:
                textos[h] = 'ERR ' + str(e)[:120]
        hall = {}
        for k, v in textos.items():
            for line in v.split('\n'):
                l = line.strip()
                if not l or l.startswith('ERR'): continue
                l2 = re.sub(r'Zz\w+|ZZ\w+', '', l)
                if W.search(l2) and not (lang == 'en' and OK_ES.search(l2) and not W.search(OK_ES.sub('', l2))):
                    hall.setdefault(k, []).append(l[:140])
        res[lang] = {'hojas_con_texto': sum(1 for v in textos.values() if v and not v.startswith('ERR')), 'errores_hoja': {k: v for k, v in textos.items() if v.startswith('ERR')},
                     'raro': hall, 'errores_consola': errs[:5]}
        json.dump(textos, open(f'/tmp/claude-0/p059/c/textos-{lang}.json', 'w'), ensure_ascii=False, indent=0)
        await ctx.close()
    print(json.dumps(res, ensure_ascii=False, indent=1))
correr(main)
