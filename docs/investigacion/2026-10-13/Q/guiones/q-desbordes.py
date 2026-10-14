# [Q, 13 oct: adaptada de pro-opciones/guiones/pf-desbordes.py; casos de lo que eligió Wilmer; la etiqueta PRO (14 oct: con contorno) también cumple la letra de 14 px; 14 oct: caso nuevo de la bienvenida con la escena; 14 oct, tarde: ese caso pasa a ser la bienvenida con el barrio]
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
CAS = []   # (nombre, qs, modo, datos extra, js, raíz, pieza)
def A(nom, modo, js, raiz, pieza, datos='', qs=''): CAS.append((nom, qs, modo, datos, js, raiz, pieza))
A('pf1c-plata-sin', 'sin', "tab='savings';render()", '#view', '#view .pf-entry')
A('pf1c-ajustes-sin-fila', 'sin', "shSettings()", '#view', '#view [data-action=reset]')
A('pf1c-hoja-sin', 'sin', "shPro()", '#sheet', '#sheet [data-action=pp-see]')
A('pf1c-hoja-con', 'pro', "shPro()", '#sheet', '#sheet [data-action=pf-off]')
A('pf1c-plata-con', 'pro', "tab='savings';render()", '#view', '#view .pf-entry')
A('sello-hoja-72', 'sin', "shPro()", '#sheet', '#sheet .pf-seal-72')
A('pf2-hoja-pegado', 'pro', "maqPegar(0)", '#sheet', '#sheet .pf-chips')
A('pf2-hoja-pegado-largo', 'pro', "pfTake('Compra aprobada por ₡123,456,789.00 en SUPERMERCADO CON UN NOMBRE MUY LARGO DE VERDAD SA el 05/10/2026.')", '#sheet', '#sheet .pf-chips')
A('pf2-lista', 'pro', "maqPegar(1);closeSheet(true);shPfList()", '#sheet', '#sheet .pf-it')
A('pf2-lista-grande', 'pro', "shPfList()", '#sheet', '#sheet .pf-it', GRANDE)
A('tu-mes-cajitas', 'pro', "tab='savings';render()", '#view', '#payOrder .pf-mes #pfQ1')
A('tu-mes-cajitas-grande', 'pro', "tab='savings';render()", '#view', '#payOrder .pf-mes #pfQ1', GRANDE)
A('tu-mes-fila', 'pro', "tab='savings';render()", '#view', '#payOrder .pf-mes [data-action=pf-q]', '', '?q=fila')
A('tu-mes-fila-grande', 'pro', "tab='savings';render()", '#view', '#payOrder .pf-mes [data-action=pf-q]', GRANDE, '?q=fila')
A('quincena-hoja', 'pro', "shPfQuin()", '#sheet', '#sheet .pp-q')
A('hoy-con-consejo', 'sin', "tab='today';render()", '#view', '#moneyTip')
A('hoy-con-consejo-y-pro', 'pro', "tab='today';render()", '#view', '#moneyTip')
A('hoy-despues-de-pagar', 'pro', "tab='today';render();justPaid=true;render(true)", '#view', '#tipCard')
A('ya-pague-abre', 'pro', "tab='today';render();shPay('d1',140000)", '#sheet', '#ypB')
A('ya-pague-escribiendo', 'pro', "tab='today';render();shPay('d1',140000);setTimeout(()=>{const f=document.getElementById('pTotal');f.value='100,000';f.dispatchEvent(new Event('input',{bubbles:true}));},50)", '#sheet', '#ypB')
A('ya-pague-no-alcanza', 'pro', "tab='today';render();shPay('d1',10000)", '#sheet', '#pOver')
A('ya-pague-grande', 'pro', "tab='today';render();shPay('d2',123456789)", '#sheet', '#ypB')
A('ya-pague-grande-no-alcanza', 'pro', "tab='today';render();shPay('d1',1000)", '#sheet', '#pOver')
A('bienvenida-barrio', 'pro', "document.body.classList.add('menos-texto');S.onboarded=false;onbStep=0;save();render(true)", '#view', '#view .bz-escena .bz-camara')   # 14 oct (tarde): la bienvenida con el barrio (bloque 13); reemplaza el caso de la escena fija; nada fuera de pantalla ni scroll de lado
A('ingreso-a', 'pro', "shSettings('sSal')", '#sheet', '#sheet .ing-duo')
A('ingreso-a-cambiar-con-quincena', 'pro', "shSettings('sSal');document.getElementById('ingChg').click()", '#sheet', '#pQon')
A('ingreso-a-cambiar-con-quincena-grande', 'pro', "shSettings('sSal');document.getElementById('ingChg').click()", '#sheet', '#pQa', GRANDE)
ANCHOS = (320, 360, 390)
CSS_R = '.mini .num{font-size:70px!important}.hint,.body,.lead{font-size:11px!important}.pf-chips .chip{min-height:30px!important}.pf-ib .btn{min-height:30px!important}#view .pf-entry .door,#payOrder .pf-mes .row-btn{min-height:30px!important;padding:0!important}.pf-qt span{font-size:12px!important}.pp-pair .btn{width:30px!important;min-width:20px!important}#sheet .row-btn small,#sheet p.money{font-size:11px!important}#view *,#sheet *{font-size:11px!important}'
async def main(b):
    res = {}; errs = []; casos = 0
    for W in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                for nom, qs, modo, datos, js, raiz, pieza in CAS:
                    if SEL and not any(nom.startswith(s) for s in SEL): continue
                    ctx, pg = await abrir(b, 'Q', W, 844, tema, lang, qs=qs, modo=modo)
                    if ROMPER: await pg.add_style_tag(content=CSS_R)
                    try:
                        if datos: await pg.evaluate(datos + "save();render()"); await pg.wait_for_timeout(200)
                        await pg.evaluate(js)
                    except Exception as e: res[f'{nom}|{W}|{tema}|{lang}'] = {'error': str(e)[:120]}; await ctx.close(); continue
                    await pg.wait_for_timeout(500 if raiz == '#sheet' else 2500 if "tab='today'" in js else 800)   # los carretes de Hoy ruedan hasta 1,8 s: se mide cuando ya pararon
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
