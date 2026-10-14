# «No cambia lo que no se tocó» (brief Q §3.3). Dos partes, 7 ejemplos × es y en × día y noche:
# 1. Con el PRO apagado, Q es la O con la hoja A (maq-OA, md5 ffa287ee) en las 4 pestañas y en las hojas que el PRO toca; las únicas diferencias que se aceptan, nombradas una por una:
#      · Tu plata sin el PRO (pp-door): la fila de PF1 C (el bloque .pf-entry) y nada más. Sin ninguna clase en <body>: idéntica.
#      · Hoy: «¿Sabías que…?» al final (pf4b B): el bloque #moneyTip y nada más.
#      · Tu plata sin el PRO (pp-door): sin «¿Sabías que…?» (dis-q-consejo A, 13 oct): el bloque #moneyTip de la O y nada más. Sin clase: lo conserva.
#      · «Lo básico» sin el PRO (pp-door): la puerta 11b (el bloque .pp-doors, de la P) y nada más.
#      · «Ya pagué»: es de PF6, no del PRO: tiene que ser distinta de la O (cajitas solas, comas).
# 2. Con el PRO encendido, Q con «?q=fila» es PF con lo que eligió Wilmer (maq-PF, md5 8fb70f06, con PFV fijado a esas opciones): Tu plata, Ajustes y las hojas del PRO iguales, salvo el sello (caja punteada), el consejo de Hoy y la hoja del ingreso (A).
# Uso: python3 q-igual.py [--romper]   --romper: en la parte 1 prende el PRO en Q (Tu plata cambia: tiene que fallar) y en la parte 2 saca el «?q=fila» (Tu plata cambia: tiene que fallar).
import sys, os, asyncio, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
ROMPER = '--romper' in sys.argv
DEMOS = ['base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas']
VIEW = "(()=>document.getElementById('view').innerHTML)()"
SHEET = "(()=>{const s=document.getElementById('sheet');return s.classList.contains('open')?document.getElementById('sheetBody').innerHTML:'(cerrada)'})()"
HOJAS = [('lo básico', "shEss()"), ('ingreso', "shSettings('sSal')"), ('por día', "shWeek()"), ('pagos del mes', "shMonth()"), ('ajustes', "shSettings()"), ('hoja de la deuda', "dhist(S.debts[0].id)" if False else "shSettings()")]
HOJAS = HOJAS[:5]
def sin_entrada(h): return re.sub(r'<div class="doors pf-entry">.*?</div>', '', h, flags=re.S)
def sin_puerta(h): return re.sub(r'<div class="doors pp-doors">.*?</div>', '', h, flags=re.S)   # la puerta 11b de «Lo básico» (de la P: solo con pp-door): sigue y abre la misma hoja
def sin_consejo(h): return re.sub(r'<section class="card" id="moneyTip">.*?</section>', '', h, flags=re.S)
FRASE_DIA = ('Lo que te queda en el mes, repartido parejo entre los días de un pago al siguiente.', 'What you have left this month, split evenly over the days from one payday to the next.')
def sin_frase_dia(h):   # dis-o10-menos-texto A (13 oct): la hoja «Por día» de la Q ya no lleva la frase de arriba; se la quita solo a la O, y solo esa frase
    for f in FRASE_DIA: h = h.replace('<p class="body">' + f + '</p>', '')
    return h
def sin_sello(h): return re.sub(r'<span class="pf-seal pf-seal-44"[^>]*>[^<]*</span>', '', re.sub(r'<div class="pf-seal pf-seal-72"[^>]*>[^<]*</div>', '', h))
async def foto(b, app, clase, lang, tema, v=None, qs='', pagar=False, tabs=('today', 'debts', 'savings', 'progress')):
    ctx, pg = await abrir(b, app, 390, 844, tema, lang, v=v, modo='o', nav=False, demo='base', qs=qs)
    if clase: await pg.evaluate("document.body.classList.add('%s');render()" % clase)
    out = {}
    for dm in DEMOS:
        await pg.evaluate("closeSheet(true);loadDemo('%s');S.lang='%s';S.toured=true;S.tips={debts:1,progress:1,money:1};save();render()" % (dm, lang)); await pg.wait_for_timeout(250)
        for tb in tabs:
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
async def parte1(b):
    mal = []; n = 0; dif = {}; ya = []
    for clase in ('', 'pp-door'):
        for lang in ('es', 'en'):
            for tema in ('light', 'dark'):
                o, eo = await foto(b, 'OA', '', lang, tema, pagar=True)
                q, eq = await foto(b, 'Q', 'pp-on' if ROMPER else clase, lang, tema, pagar=True)
                for k, v in o.items():
                    if k.endswith('/hoja ya pagué'): ya.append(v != q.get(k)); continue
                    n += 1; x = q.get(k, '')
                    if k.endswith('/today'): x = sin_consejo(x)
                    if k.endswith('/hoja por día'): dif.setdefault('frase de arriba en «Por día» (sale)', []).append(any(f in v for f in FRASE_DIA) and not any(f in x for f in FRASE_DIA)); v = sin_frase_dia(v)
                    if (k.endswith('/savings') or '/hoja ' in k) and clase == 'pp-door': v = sin_consejo(v)   # dis-q-consejo A (las hojas traen Tu plata detrás)
                    if k.endswith('/savings') or '/hoja ' in k: x = sin_entrada(x)
                    if clase == 'pp-door' and k.endswith('/hoja lo básico'): x = sin_puerta(x)
                    if v != x: mal.append(f'{clase or "sin clase"} {lang}/{tema} {k}: distinto ({len(v)} contra {len(x)} caracteres)')
                    # lo que se saca de Q tiene que existir donde se dice (si no, la normalización no probaría nada)
                    if k.endswith('/today'): dif.setdefault('consejo en Hoy', []).append('id="moneyTip"' in q.get(k, ''))
                    if k.endswith('/savings') and clase == 'pp-door': dif.setdefault('consejo en Tu plata de la O (pp-door; sale)', []).append('id="moneyTip"' in o.get(k, ''))
                    if k.endswith('/savings') and clase == 'pp-door': dif.setdefault('fila en Tu plata (pp-door)', []).append('pf-entry' in q.get(k, '') or ROMPER)
                    if k.endswith('/hoja lo básico') and clase == 'pp-door' and not k.startswith('tight/'): dif.setdefault('puerta 11b en «Lo básico» (pp-door; con «No alcanza» la P no la ofrece)', []).append('pp-doors' in q.get(k, '') or ROMPER)
                if eo or eq: mal.append(f'{clase} {lang}/{tema} consola: OA {eo[:2]} · Q {eq[:2]}')
    return n, mal, dif, ya
async def parte2(b):
    mal = []; n = 0; V = PFVQ
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            R = {}
            for app in ('PF', 'Q'):
                ctx, pg = await abrir(b, app, 390, 844, tema, lang, v=V if app == 'PF' else None, modo='pro', qs='' if (ROMPER or app == 'PF') else '?q=fila')
                await pg.evaluate("ppS().g.forEach((x,i)=>{x.id='i'+i});save();render()")
                o = {}
                for tb in ('savings', 'debts', 'progress'):
                    await pg.evaluate("closeSheet(true);tab='%s';render()" % tb); await pg.wait_for_timeout(250); o[tb] = await pg.evaluate(VIEW)
                for nom, js in (('s2a', 'shS2a()'), ('gastado', 'shSpent()'), ('oferta', 'shOffer()'), ('pro', 'shPro()'), ('lo básico', 'shEss()'), ('quincena', 'shPfQuin()'), ('lista', 'shPfList()'), ('ahorro', 'shPfFund()'), ('gastos del año', 'shPfYear()'), ('un gasto', "shPfItem(ppS().g[0].id)")):
                    await pg.evaluate("closeSheet(true);setScr=null;tab='savings';render()"); await pg.wait_for_timeout(150); await pg.evaluate(js); await pg.wait_for_timeout(300)
                    o['hoja ' + nom] = await pg.evaluate(SHEET)
                await pg.evaluate("closeSheet(true);shSettings()"); await pg.wait_for_timeout(300); o['ajustes'] = await pg.evaluate(VIEW)
                R[app] = (o, list(pg.errs)); await ctx.close()
            for k in R['PF'][0]:
                n += 1
                if R['PF'][0][k] != sin_sello(R['Q'][0].get(k, '')): mal.append(f'PF con lo elegido contra Q?q=fila {lang}/{tema} {k}: distinto')
            if R['PF'][1] or R['Q'][1]: mal.append(f'consola {lang}/{tema}: {R["PF"][1][:1]} {R["Q"][1][:1]}')
    return n, mal
async def main(b):
    n1, mal1, dif, ya = await parte1(b)
    print('parte 1 · romper (PRO encendido en Q):', ROMPER, '| comparaciones OA contra Q con el PRO apagado:', n1, '| distintas:', len(mal1))
    for x in mal1[:8]: print('  ', x)
    print('   lo que se saca de Q existe donde se dice:', {k: f'{sum(v)} de {len(v)}' for k, v in dif.items()}, '| «Ya pagué» distinta de la OA:', sum(ya), 'de', len(ya))
    n2, mal2 = await parte2(b)
    print('parte 2 · romper (sin ?q=fila):', ROMPER, '| comparaciones PF (con lo elegido) contra Q?q=fila:', n2, '| distintas:', len(mal2))
    for x in mal2[:8]: print('  ', x)
    if ROMPER: ok = len(mal1) > 0 and len(mal2) > 0
    else: ok = not mal1 and not mal2 and all(all(v) for v in dif.values()) and all(ya)
    print('OK' if ok else 'FALLA'); return ok
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
