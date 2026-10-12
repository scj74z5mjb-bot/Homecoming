# Desbordes de cada variante (la medida de p-desbordes.py de la P: la misma función de medir, comprobada al arrancar contra la de p-desbordes.py).
# Falla si: scroll de lado; un elemento con el borde fuera de [0, ancho]; texto visible de menos de 14 px; botón, fila, campo o botón de .seg de menos de 44 px de alto
# (o de ancho, los botones); texto de una cajita fuera de su cajita; o si falta la pieza que el caso tiene que mostrar.
# 320, 360 y 390; día y noche; español e inglés. Con el «Ejemplo del PRO» y, en Tu plata, también con montos de 9 cifras («grande»).
# Uso: python3 pf-desbordes.py [--romper] [--solo=prefijo]
import sys, os, asyncio, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf_comun import *
PD = os.path.join(SP, 'pub', 'guiones', 'p-desbordes.py')
_lit = lambda t: re.search(r'JS = """(.*?)"""', t, re.S).group(1)
JS = _lit(open(PD, encoding='utf-8').read())
assert _lit(open(os.path.join(SP, 'pub', 'guiones', 'o-desbordes.py'), encoding='utf-8').read()) == JS, 'la función de medir de la P ya no es la de la O'
ROMPER = '--romper' in sys.argv
SEL = [a[7:] for a in sys.argv[1:] if a.startswith('--solo=')]
GRANDE = "S.salary=145000000;S.essentials=80000000;S.budget=52000000;S.fund.monthly=6000000;S.pro=Object.assign({},ppS(),{g:[{id:'g1',d:'2026-10-05',a:2000000,g:'q',m:'SUPERMERCADO CON UN NOMBRE MUY LARGO DE VERDAD SA',k:''},{id:'g2',d:'2026-10-04',a:35000000,g:'b',m:'FERRETERIA',k:'rec'}],q:{on:true,a:70000000}});"
CAS = []   # (nombre, variante, modo, datos extra, js, raíz, pieza)
def A(nom, var, modo, js, raiz, pieza, datos=''): CAS.append((nom, var, modo, datos, js, raiz, pieza))
A('pf1-plata-sin', 'pf1-a', 'sin', "tab='savings';render()", '#view', '#view .pf-entry')
A('pf1-ajustes-sin', 'pf1-a', 'sin', "shSettings()", '#view', '#view [data-action=pf-pro]')
A('pf1-hoja-sin', 'pf1-a', 'sin', "shPro()", '#sheet', '#sheet [data-action=pp-see]')
A('pf1-hoja-con', 'pf1-a', 'pro', "shPro()", '#sheet', '#sheet [data-action=pf-off]')
A('pf1-plata-con', 'pf1-c', 'pro', "tab='savings';render()", '#view', '#view .pf-entry')
A('pf2a-a-hoja', 'pf2a-a', 'pro', "maqPegar(0)", '#sheet', '#sheet .pf-chips')
A('pf2a-b-hoja', 'pf2a-b', 'pro', "maqPegar(0)", '#sheet', '#sheet [data-action=pf-ok]')
A('pf2a-a-hoja-largo', 'pf2a-a', 'pro', "pfTake('Compra aprobada por ₡123,456,789.00 en SUPERMERCADO CON UN NOMBRE MUY LARGO DE VERDAD SA el 05/10/2026.')", '#sheet', '#sheet .pf-chips')
A('pf2b-1-plata', 'pf2b-1', 'pro', "tab='savings';render()", '#view', '#pfSpent .pf-row')
A('pf2b-1-plata-grande', 'pf2b-1', 'pro', "tab='savings';render()", '#view', '#pfSpent .pf-row', GRANDE)
A('pf2b-1-lista', 'pf2b-1', 'pro', "maqPegar(1);closeSheet(true);shPfList()", '#sheet', '#sheet .pf-it')
A('pf2b-1-lista-grande', 'pf2b-1', 'pro', "shPfList()", '#sheet', '#sheet .pf-it', GRANDE)
A('pf2b-1-por-confirmar', 'pf2a-b', 'pro', "maqPegar(0);closeSheet(true);shPfList()", '#sheet', '#sheet .pf-sec')
A('pf2b-2-plata', 'pf2b-2', 'pro', "tab='savings';render()", '#view', '#pfSpent .pp-bar')
A('pf2b-2-plata-grande', 'pf2b-2', 'pro', "tab='savings';render()", '#view', '#pfSpent .pf-line', GRANDE)
A('pf2b-3-plata', 'pf2b-3', 'pro', "tab='savings';render()", '#view', '#pfKa')
A('pf2b-3-plata-resultado', 'pf2b-3', 'pro', "document.getElementById('pfKa').value='78000';pfKgo()", '#view', '#pfSpent .pf-kr')
A('pf3-a-plata', 'pf3-a', 'pro', "tab='savings';render()", '#view', '#pfQ1')
A('pf3-a-plata-grande', 'pf3-a', 'pro', "tab='savings';render()", '#view', '#pfQ1', GRANDE)
A('pf3-b-plata', 'pf3-b', 'pro', "tab='savings';render()", '#view', '#payOrder .pf-mes')
A('pf3-b-plata-grande', 'pf3-b', 'pro', "tab='savings';render()", '#view', '#payOrder .pf-mes', GRANDE)
A('pf3-c-plata', 'pf3-c', 'pro', "tab='savings';render()", '#view', '#pfQuin .pf-qbars')
A('pf3-c-plata-grande', 'pf3-c', 'pro', "tab='savings';render()", '#view', '#pfQuin .pf-qbars', GRANDE)
A('pf3-hoja', 'pf3-a', 'pro', "shPfQuin()", '#sheet', '#sheet .pp-q')
A('pf4-a-plata', 'pf4-a', 'pro', "tab='savings';render()", '#view', '#pfQ1')
A('pf4-b-plata', 'pf4-b', 'pro', "tab='savings';render()", '#view', '#payOrder .pf-mes')
A('pf4-b-plata-grande', 'pf4-b', 'pro', "tab='savings';render()", '#view', '#payOrder .pf-mes', GRANDE)
A('pf4-c-plata', 'pf4-c', 'pro', "tab='savings';render()", '#view', '#pfShort')
A('pf4-c-plata-grande', 'pf4-c', 'pro', "tab='savings';render()", '#view', '#pfShort', GRANDE)
A('pf4-c-hoja-ahorro', 'pf4-c', 'pro', "shPfFund()", '#sheet', '#sheet #fundBtns')
A('pf4-c-hoja-anuales', 'pf4-c', 'pro', "shPfYear()", '#sheet', '#sheet [data-action=yearly-view]')
A('pf6-hoja', 'pf6', 'pro', "tab='today';render();shPay('d1',140000);setTimeout(()=>{const f=document.getElementById('pTotal');f.value='100000';f.dispatchEvent(new Event('input',{bubbles:true}));},50)", '#sheet', '#ypB')
A('pf6-hoja-grande', 'pf6', 'pro', "tab='today';render();shPay('d2',123456789)", '#sheet', '#ypB')
ANCHOS = (320, 360, 390)
CSS_R = '.mini .num{font-size:70px!important}.hint,.body,.lead{font-size:11px!important}.pf-chips .chip{min-height:30px!important}.pf-ib .btn{min-height:30px!important}#view .pf-entry .door,#payOrder .pf-mes .row-btn{min-height:30px!important;padding:0!important}.pf-qt span{font-size:12px!important}.pp-pair .btn{width:30px!important;min-width:20px!important}#sheet .row-btn small,#sheet p.money{font-size:11px!important}'
async def main(b):
    res = {}; errs = []; casos = 0
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                for nom, var, modo, datos, js, raiz, pieza in CAS:
                    if SEL and not any(nom.startswith(s) for s in SEL): continue
                    ctx, pg = await abrir(b, 'PF', W, 844, tema, lang, v=VARS[var], modo=modo)
                    if ROMPER: await pg.add_style_tag(content=CSS_R)
                    try:
                        if datos: await pg.evaluate(datos + "save();render()"); await pg.wait_for_timeout(200)
                        await pg.evaluate(js)
                    except Exception as e: res[f'{nom}|{W}|{tema}|{lang}'] = {'error': str(e)[:120]}; await ctx.close(); continue
                    await pg.wait_for_timeout(500 if raiz == '#sheet' else 800)
                    r = await pg.evaluate(JS, raiz); r['pieza'] = await pg.evaluate("(s)=>!!document.querySelector(s)", pieza)
                    res[f'{nom}|{W}|{tema}|{lang}'] = r; casos += 1; errs += pg.errs; await ctx.close()
    def malo(v): return 'error' in v or v.get('vacio') or not v.get('pieza') or v.get('scrollW', 0) > v.get('W', 9999) or v.get('hojaScroll') or v.get('fuera') or v.get('chica') or v.get('bajos') or v.get('angostos') or v.get('cajaMal')
    malos = {k: v for k, v in res.items() if malo(v)}
    print('romper:', ROMPER, '| casos:', casos, '| errores de consola:', sorted(set(errs))[:3] or 'ninguno', '| casos con alguna falla:', len(malos))
    por = {}
    for k, v in malos.items():
        nom = k.split('|')[0]
        for tipo_ in ('error', 'vacio', 'hojaScroll'):
            if v.get(tipo_): por.setdefault((nom, tipo_), set()).add(k)
        if not v.get('pieza'): por.setdefault((nom, 'falta la pieza'), set()).add(k)
        if v.get('scrollW', 0) > v.get('W', 9999): por.setdefault((nom, 'scroll'), set()).add(k)
        for tipo_ in ('fuera', 'chica', 'bajos', 'angostos', 'cajaMal'):
            for x in v.get(tipo_, []): por.setdefault((nom, tipo_, x.rsplit(' ', 1)[0]), set()).add(k)
    for kk in sorted(por, key=str)[:50]: print(' ', kk, len(por[kk]), 'casos, p.ej.', sorted(por[kk])[0])
    if ROMPER:
        sin = sorted(set(k.split('|')[0] for k in res) - set(k.split('|')[0] for k in malos))
        print('casos que NO fallaron con el sabotaje:', sin or 'ninguno')
    os.makedirs(f'{SP}/salidas', exist_ok=True)
    json.dump(res, open(f'{SP}/salidas/pf-desbordes{"-romper" if ROMPER else ""}.json', 'w'), ensure_ascii=False, indent=1)
    ok = (not malos and not errs) if not ROMPER else len(malos) == casos
    print('OK' if ok else 'FALLA'); return ok
sys.exit(0 if asyncio.run(con_navegador(main)) else 1)
