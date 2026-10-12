# Con el PRO apagado, la maqueta P es la O cerrada tal cual: el mismo HTML en cada pestaña y en cada hoja que el PRO toca.
# Compara maq-O (la O cerrada, md5 910c0c51) con maq-P sin clase en <body>: los 7 ejemplos × 4 pestañas × es y en × día y noche, y las hojas
# «Lo básico», el ingreso (con aguinaldo y salario escolar), «Por día», «Qué podés mover» (ejemplo que no alcanza) y «Pagos de este mes».
# Además: con «pp-door» (sin el PRO, con la puerta 11b) lo único distinto es la hoja «Lo básico» (la fila de la puerta).
# Uso: python3 p-igual.py [--romper]   --romper enciende el PRO en P (tiene que fallar: Tu plata cambia).
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p_comun import *
ROMPER = '--romper' in sys.argv
DEMOS = ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas']
VIEW = "(()=>document.getElementById('view').innerHTML)()"
SHEET = "(()=>{const s=document.getElementById('sheet');return s.classList.contains('open')?document.getElementById('sheetBody').innerHTML:'(cerrada)'})()"
HOJAS = [('lo básico', "shEss()"), ('ingreso', "shSettings('sSal')"), ('por día', "shWeek()"), ('pagos del mes', "shMonth()"), ('ajustes', "shSettings()")]
async def foto(b, app, clase, lang, tema):
    ctx, pg = await abrir(b, app, 390, 844, tema, lang, pildora=False)
    if clase: await pg.evaluate("document.body.classList.add('%s');render()" % clase)
    out = {}
    for dm in DEMOS:
        await pg.evaluate("closeSheet(true);loadDemo('%s');S.lang='%s';S.toured=true;S.tips={debts:1,progress:1,money:1};save();render()" % (dm, lang)); await pg.wait_for_timeout(300)
        for tb in ('today', 'debts', 'savings', 'progress'):
            await pg.evaluate("closeSheet(true);tab='%s';render()" % tb); await pg.wait_for_timeout(250)
            out[f'{dm}/{tb}'] = await pg.evaluate(VIEW)
        await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(200)
        for nom, js in HOJAS:
            await pg.evaluate("closeSheet(true)"); await pg.wait_for_timeout(150)
            try: await pg.evaluate(js)
            except Exception as e: out[f'{dm}/hoja {nom}'] = 'ERROR ' + str(e)[:80]; continue
            await pg.wait_for_timeout(350)
            out[f'{dm}/hoja {nom}'] = await pg.evaluate(SHEET) + '|' + await pg.evaluate(VIEW)
            await pg.evaluate("closeSheet(true);setScr=null;tab='savings';render()"); await pg.wait_for_timeout(150)
        if dm == 'tight':
            await pg.evaluate("closeSheet(true);shMove()"); await pg.wait_for_timeout(300)
            out['tight/hoja qué podés mover'] = await pg.evaluate(SHEET)
            await pg.evaluate("document.querySelector('#sheet [data-action=ess]').click()"); await pg.wait_for_timeout(350)
            out['tight/hoja lo básico desde 6b'] = await pg.evaluate(SHEET)
    errs = list(pg.errs); await ctx.close()
    return out, errs
async def main(b):
    mal = []; n = 0; difs_door = []
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            o, eo = await foto(b, 'O', '', lang, tema)
            p, ep = await foto(b, 'P', 'pp-on' if ROMPER else '', lang, tema)
            for k in o:
                n += 1
                if o[k] != p.get(k): mal.append(f'{lang}/{tema} {k}: distinto ({len(o[k])} contra {len(p.get(k) or "")} caracteres)')
            if eo or ep: mal.append(f'{lang}/{tema} consola: O {eo[:2]} · P {ep[:2]}')
            if not ROMPER and tema == 'light':
                d, ed = await foto(b, 'P', 'pp-door', lang, tema)
                difs_door += [f'{lang} {k}' for k in o if o[k] != d.get(k)]
                if ed: mal.append(f'{lang} consola con pp-door: {ed[:2]}')
    print('romper (PRO encendido en P):', ROMPER, '| comparaciones O contra P sin PRO:', n, '| distintas:', len(mal))
    for x in mal[:12]: print('  ', x)
    if not ROMPER:
        esperadas = sorted(set(k.split(' ', 1)[1] for k in difs_door))
        print('con pp-door (sin el PRO, puerta 11b), distintas:', len(difs_door), '· cuáles:', esperadas)
        bien = all(k.endswith('/hoja lo básico') for k in esperadas) and len(esperadas) >= 1
        if not bien: mal.append('con pp-door cambia algo más que la hoja «Lo básico», o no cambia nada: ' + str(esperadas))
    print('OK' if not mal else 'FALLA')
    return not mal
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
