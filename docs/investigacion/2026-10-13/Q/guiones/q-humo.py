# [Q, 13 oct: adaptada de pro-opciones/guiones/pf-humo.py; las dos formas de la quincena (cajitas y «?q=fila»), la hoja A con la quincena del PRO, «Ya pagué» que no alcanza y con 7 cifras]
# Prueba de humo (ESTADO 7b, 9 oct): cada variante, con el PRO y sin él, en español y en inglés: las 4 pestañas, Ajustes y TODAS las hojas de la copia
# (cada función sh… del código, con datos de ejemplo), más lo que se toca en PF2 (pegar, grupo, confirmar, la lista, el cuadre). Falla con cualquier error de página
# o de consola, o si se ve «undefined», «NaN», «null», «Infinity» o una llave «{…}» sin llenar en la pantalla o en la hoja.
# Uso: python3 pf-humo.py [--romper]   --romper deja sin llenar la llave de «Esta semana anotaste {amount}» (un error de tipeo en el diccionario): tiene que fallar; se detiene en la primera variante con falla.
import sys, os, asyncio, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
ROMPER = '--romper' in sys.argv
SRC = open(f'{SP}/maq-Q/index.sinwebp.html', encoding='utf-8').read()
FUN = sorted(set(re.findall(r'function (sh[A-Z]\w*)\(', SRC)))
ARGS = {'shDebt': "'d1'", 'shHist': "'d1'", 'shFund': "'add'", 'shPay': "'d1',140000", 'shPayHoy': "'d1',140000", 'shPfItem': "ppS().g[0].id", 'shSetField': "'sal'",
        'shSettings': "", 'shStk': "(typeof ACH!=='undefined'&&ACH[0]&&ACH[0].id)||'pay1'", 'shSyncKey': "'ABCDEFGHIJKLMNOPQRST'", 'shWhatIf': "'extra'", 'shYearly': "S.yearly[0].id", 'shYearlyView': "S.yearly[0].id"}
MALO = r"\bundefined\b|\bNaN\b|\bnull\b|\bInfinity\b|\{[a-z_]+\}"
async def chequeo(pg, donde, malos):
    t = await pg.evaluate("(()=>{const v=document.getElementById('view').innerText,s=document.getElementById('sheet'),h=s.classList.contains('open')?s.innerText:'';return v+'\\n'+h})()")
    m = re.findall(MALO, t)
    if m: malos.append((donde, sorted(set(m))))
async def main(b):
    malos = []; errs = []; estados = 0
    VQ = (('q-cajitas', ''), ('q-fila', '?q=fila'))
    for k, qs in VQ:
        for tema, modo in ((t_, m_) for t_ in ('light', 'dark') for m_ in ('pro', 'sin', 'o')):   # el revisor (13 oct): también de noche y con «La O, tal cual»
            if k == 'q-fila' and modo == 'o': continue   # ?q=fila no cambia nada sin el PRO
            for lang in ('es', 'en'):
                ctx, pg = await abrir(b, 'Q', 390, 844, tema, lang, qs=qs, modo=modo)
                if ROMPER: await pg.evaluate("I18N.es.pf_week=I18N.es.pf_week.replace('{amount}','{monto}');I18N.en.pf_week=I18N.en.pf_week.replace('{amount}','{monto}');render(true)")
                for tb in ('today', 'debts', 'savings', 'progress'):
                    await pg.evaluate("closeSheet(true);setScr=null;tab='%s';render()" % tb); await pg.wait_for_timeout(250); estados += 1; await chequeo(pg, f'{k}/{tema}/{modo}/{lang}/{tb}', malos)
                await pg.evaluate("closeSheet(true);shSettings()"); await pg.wait_for_timeout(300); estados += 1; await chequeo(pg, f'{k}/{tema}/{modo}/{lang}/ajustes', malos)
                for f in FUN:
                    await pg.evaluate("closeSheet(true);setScr=null;tab='savings';render()"); await pg.wait_for_timeout(100)
                    try: await pg.evaluate("%s(%s)" % (f, ARGS.get(f, '')))
                    except Exception as e: malos.append((f'{k}/{tema}/{modo}/{lang}/{f}', 'reventó: ' + str(e).split('\n')[0][:100])); continue
                    await pg.wait_for_timeout(220); estados += 1; await chequeo(pg, f'{k}/{tema}/{modo}/{lang}/{f}', malos)
                for js in ("closeSheet(true);tab='today';render();justPaid=true;render(true)", "closeSheet(true);tab='today';justPaid=false;render()"):
                    await pg.evaluate(js); await pg.wait_for_timeout(250); estados += 1; await chequeo(pg, f'{k}/{tema}/{modo}/{lang}/{js[:40]}', malos)
                if modo == 'pro':
                    for js in ("closeSheet(true);tab='savings';render();maqPegar(0)", "pfSetK(ppS().g.concat(ppS().p||[]).slice(-1)[0].id,'gus')", "closeSheet(true);maqPegar(1)", "closeSheet(true);shPfList()",
                               "closeSheet(true);shPfQuin()", "closeSheet(true);shSettings('sSal');document.getElementById('ingChg').click()", "closeSheet(true);shPay(S.debts[0].id,10000)", "closeSheet(true);shPay(S.debts[0].id,1234567)"):
                        try: await pg.evaluate(js)
                        except Exception as e: malos.append((f'{k}/{tema}/{modo}/{lang}/{js[:30]}', 'reventó: ' + str(e).split('\n')[0][:100])); continue
                        await pg.wait_for_timeout(250); estados += 1; await chequeo(pg, f'{k}/{tema}/{modo}/{lang}/{js[:40]}', malos)
                errs += [f'{k}/{tema}/{modo}/{lang}: {e}' for e in pg.errs]; await ctx.close()
                if ROMPER and (malos or errs): break
            if ROMPER and (malos or errs): break
        if ROMPER and (malos or errs): break
    print('romper:', ROMPER, '| variantes:', len(VQ), '× con y sin el PRO × es y en | funciones de hoja:', len(FUN), '| estados mirados:', estados, '| con algo malo a la vista:', len(malos), '| errores de página o consola:', len(errs))
    for x in malos[:8]: print('  ', x)
    for x in errs[:5]: print('  ', x)
    ok = (not malos and not errs) if not ROMPER else bool(malos or errs)
    print('OK' if ok else 'FALLA'); return ok
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
