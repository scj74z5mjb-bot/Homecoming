# Dos medidas de «no cambia lo que no se tocó»:
# 1. Con el PRO apagado (sin clase en <body>), la copia de las variantes es la O cerrada tal cual: el mismo HTML en las 4 pestañas y en las hojas que el PRO toca
#    («Lo básico», el ingreso, «Por día», «Pagos de este mes», Ajustes, «Qué podés mover», «Lo básico» desde 6b), 7 ejemplos × es y en × día y noche (la medida p-igual.py de la P),
#    con dos combinaciones de PFV que prenden todo lo que no es «p». Además se compara la hoja «Ya pagué», que no es del PRO: con PF6 (y=si) tiene que cambiar y sin PF6 no.
# 2. Con todo en «p» y el PRO encendido, la copia es la P: el mismo HTML en Tu plata, Hoy, Ajustes y las hojas del PRO.
# Uso: python3 pf-igual.py [--romper]   --romper enciende el PRO en la parte 1 (tiene que fallar: Tu plata cambia) y pone t=b en la parte 2.
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
ROMPER = '--romper' in sys.argv
DEMOS = ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas']
VIEW = "(()=>document.getElementById('view').innerHTML)()"
SHEET = "(()=>{const s=document.getElementById('sheet');return s.classList.contains('open')?document.getElementById('sheetBody').innerHTML:'(cerrada)'})()"
HOJAS = [('lo básico', "shEss()"), ('ingreso', "shSettings('sSal')"), ('por día', "shWeek()"), ('pagos del mes', "shMonth()"), ('ajustes', "shSettings()")]
TODO1 = pfv(e='a', c='b', w='2', q='c', y='p'); TODO2 = pfv(e='b', c='a', w='3', q='b', t='c', y='si')
async def foto(b, app, v, clase, lang, tema, pagar=False):
    ctx, pg = await abrir(b, app, 390, 844, tema, lang, v=v, modo='o', nav=False, demo='base')
    if clase: await pg.evaluate("document.body.classList.add('%s');render()" % clase)
    out = {}
    for dm in DEMOS:
        await pg.evaluate("closeSheet(true);loadDemo('%s');S.lang='%s';S.toured=true;S.tips={debts:1,progress:1,money:1};save();render()" % (dm, lang)); await pg.wait_for_timeout(250)
        for tb in ('today', 'debts', 'savings', 'progress'):
            await pg.evaluate("closeSheet(true);tab='%s';render()" % tb); await pg.wait_for_timeout(200)
            out[f'{dm}/{tb}'] = await pg.evaluate(VIEW)
        await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(150)
        for nom, js in HOJAS + ([('ya pagué', "shPay(S.debts[0].id,140000)")] if pagar else []):
            await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(120)
            await pg.evaluate(js); await pg.wait_for_timeout(300)
            out[f'{dm}/hoja {nom}'] = await pg.evaluate(SHEET) + '|' + await pg.evaluate(VIEW)
            await pg.evaluate("closeSheet(true);setScr=null;tab='savings';render()"); await pg.wait_for_timeout(120)
        if dm == 'tight':
            await pg.evaluate("closeSheet(true);shMove()"); await pg.wait_for_timeout(250)
            out['tight/hoja qué podés mover'] = await pg.evaluate(SHEET)
            await pg.evaluate("document.querySelector('#sheet [data-action=ess]').click()"); await pg.wait_for_timeout(300)
            out['tight/hoja lo básico desde 6b'] = await pg.evaluate(SHEET)
    errs = list(pg.errs); await ctx.close()
    return out, errs
async def parte2(b, romper):
    # todo en «p» y el PRO encendido: la copia es la P
    mal = []; n = 0
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            R = {}
            for app in ('P', 'PF'):
                ctx, pg = await abrir(b, app, 390, 844, tema, lang, v=pfv(t='b') if (romper and app == 'PF') else PFV0, modo='pro')
                await pg.evaluate("ppS().g.forEach((x,i)=>{x.id='i'+i});save();render()")   # los ids de uid() son al azar: se fijan para comparar
                o = {}
                for tb in ('today', 'savings', 'debts', 'progress'):
                    await pg.evaluate("closeSheet(true);tab='%s';render()" % tb); await pg.wait_for_timeout(250); o[tb] = await pg.evaluate(VIEW)
                for nom, js in (('s2a', 'shS2a()'), ('gastado', 'shSpent()'), ('oferta', 'shOffer()'), ('lo básico', 'shEss()'), ('ingreso', "shSettings('sSal')"), ('ya pagué', "shPay(S.debts[0].id,140000)")):
                    await pg.evaluate("closeSheet(true);setScr=null;tab='savings';render()"); await pg.wait_for_timeout(150); await pg.evaluate(js); await pg.wait_for_timeout(300)
                    o['hoja ' + nom] = await pg.evaluate(SHEET)
                await pg.evaluate("closeSheet(true);shSettings()"); await pg.wait_for_timeout(300); o['ajustes'] = await pg.evaluate(VIEW)
                R[app] = (o, list(pg.errs)); await ctx.close()
            for k in R['P'][0]:
                n += 1
                if R['P'][0][k] != R['PF'][0].get(k): mal.append(f'P contra PF (todo en p) {lang}/{tema} {k}: distinto')
            if R['P'][1] or R['PF'][1]: mal.append(f'consola {lang}/{tema}: {R["P"][1][:1]} {R["PF"][1][:1]}')
    return n, mal
async def main(b):
    mal = []; n = 0; pagar_dif = {}
    for nomv, v in (('todo1', TODO1), ('todo2', TODO2)):
        for lang in ('es', 'en'):
            for tema in ('light', 'dark'):
                o, eo = await foto(b, 'O', None, '', lang, tema, pagar=True)
                p, ep = await foto(b, 'PF', v, 'pp-on' if ROMPER else '', lang, tema, pagar=True)
                for k in o:
                    if k.endswith('/hoja ya pagué'):
                        pagar_dif.setdefault(nomv, []).append(o[k] != p.get(k)); continue
                    n += 1
                    if o[k] != p.get(k): mal.append(f'{nomv} {lang}/{tema} {k}: distinto ({len(o[k])} contra {len(p.get(k) or "")} caracteres)')
                if eo or ep: mal.append(f'{nomv} {lang}/{tema} consola: O {eo[:2]} · PF {ep[:2]}')
    print('parte 1 · romper (PRO encendido):', ROMPER, '| comparaciones O contra la copia sin PRO:', n, '| distintas:', len(mal))
    for x in mal[:10]: print('  ', x)
    print('   «Ya pagué» distinta de la O: sin PF6 (todo1)', sum(pagar_dif.get('todo1', [])), 'de', len(pagar_dif.get('todo1', [])), '· con PF6 (todo2)', sum(pagar_dif.get('todo2', [])), 'de', len(pagar_dif.get('todo2', [])))
    if not ROMPER and (any(pagar_dif.get('todo1', [])) or not all(pagar_dif.get('todo2', [1]))): mal.append('«Ya pagué»: sin PF6 tiene que ser la de la O y con PF6 distinta')
    n2, mal2 = await parte2(b, ROMPER)
    print('parte 2 · romper (t=b):', ROMPER, '| comparaciones P contra la copia con todo en «p»:', n2, '| distintas:', len(mal2))
    for x in mal2[:10]: print('  ', x)
    if ROMPER: ok = len(mal) > 0 and len(mal2) > 0
    else: ok = not mal and not mal2
    print('OK' if ok else 'FALLA'); return ok
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
