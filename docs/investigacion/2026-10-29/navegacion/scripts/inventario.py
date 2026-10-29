"""Inventario de navegación de la v7.80.1 (beta-prueba): cada hoja que abre el código, cada pantalla completa y las confirmaciones.
Uso: python inventario.py <index.html> <carpeta de salida>. Saca la lista de hojas DEL CÓDIGO (cada función que llama a openSheet)
y la compara con CASOS; abre cada caso con su estado, toma la foto a 440x956 (día y noche) y mide: cajitas, filas, texto, campos, alto.
Sale con error si una función del código no tiene caso, o si un caso no abre su hoja (salvo los marcados 'no se abre' con su motivo)."""
import asyncio, json, os, re, sys
from playwright.async_api import async_playwright
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
SYNCPAIR_LINEA = next((str(i) for i, l in enumerate(open(SRC, encoding='utf-8').read().split('\n'), 1) if "openSheet(`<h3>${t('sy_pair_btn')}" in l and not l.startswith('const WEBP=')), None)  # la hoja de syncPair
APP = 'file://' + os.path.abspath(SRC)
RELOJ = '2026-10-29T10:00:00-06:00'

def hojas_del_codigo(path):
    s = ''.join(l for l in open(path, encoding='utf-8') if not l.startswith('const WEBP='))
    defs = [(m.start(), m.group(1)) for m in re.finditer(r'function\s+(\w+)\s*\(', s)]
    out = []
    for m in re.finditer(r'openSheet\(', s):
        i = m.start()
        if s[i - 9:i] == 'function ': continue
        n = [d for d in defs if d[0] < i][-1][1]
        if n not in out: out.append(n)
    asks = len(re.findall(r'(?<![\w.])ask\(', s)) - 1  # sin contar la definición
    return out, asks

def sitios_del_codigo(path):
    # cada «openSheet(» del archivo, con línea y columna como las da la pila de Chromium (contando la línea WEBP)
    out = []
    for ln, l in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
        if l.startswith('const WEBP='): continue
        for m in re.finditer(r'openSheet\(', l):
            if l[max(0, m.start() - 9):m.start()] == 'function ': continue
            out.append(f'{ln}:{m.start() + 1}')
    return out

PRO = """const P=proS();P.on=true;P.q={on:false,a:0};const e=monthParts().ess,ids=['casa','comida','pasajes','familia','gustos'],w=[.4,.3,.12,.1,.08],m={};let r=e;ids.forEach((k,i)=>{m[k]=i<4?Math.round(e*w[i]):r;r-=m[k];});bgSave(m);
proAdd(12450,'comida','Súper','mano');proAdd(23400,'comida','Feria','mano');proAdd(5100,'comida','Panadería','mano');proAdd(3500,'pasajes','','mano');proAdd(8000,'otros','','mano');"""
# (nombre de la foto, función del código, estado (demo, JS), cómo abrir, nota)
CASOS = [
 ('hoy-pagos-del-mes','shMonth','base','','shMonth()'),
 ('deudas-cuotas','shCuotas','cuotas','','shCuotas()'),
 ('deudas-deuda-por-deuda','shTotal','base','','shTotal()'),
 ('plata-ahorro-movimientos','shFundLog','base','','shFundLog()'),
 ('plata-por-dia','shPerDay','base','','shPerDay()'),
 ('pro-un-grupo','shBgGroup','base',PRO,"shBgGroup('comida')"),
 ('pro-otros','shBgList','base',PRO,"shBgList('otros')"),
 ('pro-cuanto-a-cada-grupo','shBgSplit','base',PRO,'shBgSplit()'),
 ('pro-color-de-un-grupo','shBgColor','base',PRO,"shBgColor('comida')"),
 ('pro-activar','shPro','base','','shPro()'),
 ('pro-un-gasto','shGasto','base',PRO,'shGasto(proList()[0].id)'),
 ('pro-anotar-a-mano','shHand','base',PRO,"shHand('')"),
 ('pro-pegar-lo-del-banco','shPaste','base',PRO,'shPaste()'),
 ('pro-por-quincena','shQuin','base',PRO+'S.pro.q={on:true,a:700000};','shQuin()'),
 ('plata-que-podes-mover','shMove','base','S.essentials=1225000;','shMove()'),
 ('plata-siguiente-paso-ahorro','shSavNext','base','','shSavNext()'),
 ('progreso-camino','shWay','base','','shWay()'),
 ('progreso-pagos-anotados','shPays','base','','shPays()'),
 ('hoy-instalar','shInst','base','','shInst()'),
 ('hoy-ya-pague','shPay','base','',"shPay('d1')"),
 ('hoy-pagaste-todo','shPayAll','base','',"shPayAll(S.debts[0],{plan:55500,paidNow:30000})"),
 ('hoy-plata-extra','shExtra','base','','shExtra()'),
 ('deudas-una-deuda','shHist','base','',"shHist('d1')"),
 ('deudas-por-que-este-orden','shWhy','base','','shWhy()'),
 ('progreso-un-sticker','shStk','base','','shStk(achievements()[0].id)'),
 ('progreso-album','shAlbum','base','','shAlbum()'),
 ('deudas-cambiar-deuda','shDebt','base','',"shDebt('d1')"),
 ('deudas-cambiar-mi-pago','shBudget','base','','shBudget()'),
 ('plata-y-si','shWhatIf','base','',"shWhatIf('extra')"),
 ('plata-ahorro-agregue','shFund','base','',"shFund('add')"),
 ('plata-gasto-del-ano','shYearlyView','base','',"shYearlyView(S.yearly[0].id)"),
 ('plata-gasto-del-ano-cual','shYearlyWhich','base','',"shYearlyWhich(S.yearly[0].id)"),
 ('plata-gasto-del-ano-otra-vez','shYearlyAgain','base',"S.yearly[0].paid='2026-10-10';","shYearlyAgain(S.yearly[0].id)"),
 ('plata-gasto-del-ano-cambiar','shYearly','base','',"shYearly(S.yearly[0].id)"),
 ('plata-lo-basico','shEss','base','','shEss()'),
 ('ajustes-hoja-vieja','shSettings','base','','shSettings()', 'Ajustes ya es pantalla completa: shSettings la abre (no es hoja).'),
 ('ajustes-un-dato-nombre','shSetField','base','',"shSetField('name')"),
 ('ajustes-un-dato-horas','shSetField','base','',"shSetField('hrs')"),
 ('ajustes-un-dato-lo-basico','shSetField','base','',"shSetField('ess')"),
 ('ajustes-un-dato-dia-de-pago','shSetField','base','',"shSetField('pay')"),
 ('ajustes-un-dato-ahorro','shSetField','base','',"shSetField('fund')"),
 ('ajustes-un-dato-idioma','shSetField','base','',"shSetField('lang')"),
 ('ajustes-un-dato-tema','shSetField','base','',"shSetField('theme')"),
 ('plata-lo-que-te-llega-cambiar','shIng','base','','shIng(true)'),
 ('plata-ahorro-use','shFund','base','',"shFund('use')"),
 ('plata-y-si-aumento','shWhatIf','base','',"shWhatIf('raise')"),
 ('plata-y-si-sorpresa','shWhatIf','base','',"shWhatIf('surprise')"),
 ('plata-y-si-sin-ingreso','shWhatIf','base','',"shWhatIf('job')"),
 ('deudas-agregar-deuda','shDebt','base','','shDebt()'),
 ('pro-gastos-de-un-grupo','shBgList','base',PRO,"shBgList('comida')"),
 ('plata-gasto-del-ano-agregar','shYearly','base','','shYearly()'),
 ('progreso-un-sticker-pendiente','shStk','base','','shStk(achievements().find(a=>!a.ok).id)'),
 ('ajustes-hoja-en-arma-tu-plan','shSettings','base','','wizOpen();shSettings()', 'Ajustes abierto durante Armá tu plan o la bienvenida: ahí sí es hoja.'),
 ('plata-lo-que-te-llega','shIng','base','','shIng(false)'),
 ('ajustes-respaldo','shSync','base','','shSync()', 'El respaldo está apagado en la beta (SW_RESPALDO).'),
 ('ajustes-moneda','shCurrency','base','','shCurrency()'),
 ('ajustes-mas','shMore','base','','shMore()'),
 ('ajustes-clave-de-rescate','shSyncKey','base','',"shSyncKey('ABCDEFGHJKMNPQRSTVWXYZ2345678901',true)", 'Respaldo apagado en la beta.'),
 ('ajustes-confirmar-clave','shSyncConf','base','','shSyncConf()', 'Respaldo apagado en la beta.'),
 ('ajustes-conectar-telefono','shSyncJoin','base','','shSyncJoin()', 'Respaldo apagado en la beta.'),
 ('ajustes-codigo-otro-telefono','syncPair','base','',None, 'No se abre: pide el servidor del respaldo, que está apagado en la beta.'),
]
PANTALLAS = [('pestana-hoy','today'),('pestana-deudas','debts'),('pestana-tu-plata','savings'),('pestana-tu-plata-pro','savings-pro'),('pestana-progreso','progress'),('ajustes','settings')]
MIDE = r"""(rootSel)=>{const R=document.querySelector(rootSel);const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
 const caj=[...R.querySelectorAll('.cajita,.pf-qbox')].filter(vis).length, rows=[...R.querySelectorAll('.row-btn,.door,.runway,.pay-row')].filter(e=>vis(e)&&!e.closest('.cajita')).length;
 const txt=[...R.querySelectorAll('p')].filter(e=>vis(e)&&!e.closest('.cajita')).map(e=>e.innerText.trim()).filter(Boolean);
 const words=txt.join(' ').split(/\s+/).filter(Boolean).length;
 const inputs=[...R.querySelectorAll('input:not([type=hidden]),textarea,select')].filter(vis).length, btns=[...R.querySelectorAll('button')].filter(vis).length;
 const h3=R.querySelector('h3,h1');const sh=document.getElementById('sheet');
 return {caj,rows,words,inputs,btns,title:h3?h3.innerText.trim():'',sh_scroll:sh.scrollHeight,sh_vis:Math.round(sh.getBoundingClientRect().height),parrafos:txt.slice(0,4).map(x=>x.slice(0,120))}}"""
def veredicto(m):
    if m['inputs']>0: return 'formulario' + (' con cajitas' if m['caj'] else ' sin cajitas')
    if m['caj']>0: return 'cajitas' + (' + filas' if m['rows'] else '') + (' + mucho texto' if m['words']>30 else '')
    if m['rows']>0: return 'filas sin cajitas' + (' + mucho texto' if m['words']>30 else '')
    return 'solo texto'
async def main():
    fns, asks = hojas_del_codigo(SRC)
    cubiertas = {c[1] for c in CASOS}
    faltan = [f for f in fns if f not in cubiertas]; sobran = [c for c in cubiertas if c not in fns]
    if faltan or sobran:
        print('FALTAN en el inventario:', faltan, '| casos sin función en el código:', sobran); sys.exit(1)
    res = {'funciones_del_codigo': fns, 'faltan': faltan, 'sobran': sobran, 'confirmaciones_ask': asks, 'hojas': [], 'pantallas': [], 'errores': []}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        for theme in ('light', 'dark'):
            ctx = await br.new_context(viewport={'width': 440, 'height': 956}, device_scale_factor=1.5, locale='es-CR', color_scheme=theme, timezone_id='America/Costa_Rica', reduced_motion='reduce')
            pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
            await pg.clock.install(time=RELOJ)
            await pg.goto(APP); await pg.wait_for_timeout(700)
            await pg.evaluate("()=>{const o=openSheet;openSheet=function(...a){const f=(new Error().stack.split('\\n')[2]||'');const m=f.match(/at (\\S+) .*:(\\d+):(\\d+)\\)?$/);window.__ult=m?{fn:m[1],sitio:m[2]+':'+m[3]}:{fn:'?',sitio:f};return o.apply(this,a)}}")
            async def estado(demo, js):
                await pg.evaluate("""([d,js])=>{try{if(tourI>=0)endTour()}catch(e){};try{closeSheet(true)}catch(e){};setScr=null;wiz=null;loadDemo(d);S.name='Ana';S.nameAsked=true;S.toured=true;S.tips={today:true,debts:true,savings:true,progress:true};S.pro={on:false,g:[],q:{on:false,a:0}};
                  (new Function(js))();save();tab='today';render();document.body.classList.remove('set-mode');window.scrollTo(0,0);}""", [demo, js])
                await pg.add_style_tag(content='#toast,#moreCue{visibility:hidden!important}')
                await pg.wait_for_timeout(250)
            for c in CASOS:
                nombre, fn, demo, js, abre = c[:5]; nota = c[5] if len(c) > 5 else ''
                rec = {'foto': nombre, 'fn': fn, 'nota': nota, 'theme': theme}
                if abre is None:
                    rec['abre'] = False; rec['veredicto'] = 'no se abre'; res['hojas'].append(rec); continue
                await estado(demo, js)
                await pg.evaluate("()=>{window.__ult=null}")
                try:
                    await pg.evaluate("()=>{" + abre + "}")
                except Exception as x:
                    rec['abre'] = False; rec['error'] = str(x)[:200]; res['hojas'].append(rec); continue
                await pg.wait_for_timeout(700)
                full = await pg.evaluate("()=>!!setScr")
                opened = await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')")
                rec['abre'] = bool(opened or full); rec['pantalla_completa'] = bool(full and not opened)
                u = await pg.evaluate("()=>window.__ult")
                if u: rec['llamo'] = u['fn']; rec['sitio'] = u['sitio']
                if opened and (not u or u['fn'] != fn): rec['abrio_otra'] = (u or {}).get('fn')
                if not rec['abre']:
                    res['hojas'].append(rec); continue
                m = await pg.evaluate(MIDE, '#sheetBody' if opened else '#view'); rec.update(m)
                rec['alto_pantallas'] = round(m['sh_scroll'] / 956, 2) if opened else None
                rec['mas_alta_que_la_hoja'] = bool(opened and m['sh_scroll'] > m['sh_vis'] + 4)
                rec['veredicto'] = veredicto(m)
                f = f'{OUT}/{nombre}-{theme}.jpg'; await pg.screenshot(path=f, type='jpeg', quality=78); rec['fotos'] = [os.path.basename(f)]
                if rec['mas_alta_que_la_hoja']:
                    await pg.evaluate("()=>{const s=document.getElementById('sheet');s.scrollTop=s.scrollHeight}"); await pg.wait_for_timeout(300)
                    f2 = f'{OUT}/{nombre}-{theme}-abajo.jpg'; await pg.screenshot(path=f2, type='jpeg', quality=78); rec['fotos'].append(os.path.basename(f2))
                res['hojas'].append(rec)
            for nombre, tb in PANTALLAS:
                await estado('base', PRO if tb == 'savings-pro' else '')
                if tb == 'settings':
                    await pg.evaluate("()=>{setScr={y:0};render()}")
                else:
                    await pg.evaluate("t=>{tab=t;render();window.scrollTo(0,0)}", tb.replace('-pro', ''))
                await pg.wait_for_timeout(600)
                h = await pg.evaluate("()=>document.documentElement.scrollHeight")
                n = await pg.evaluate("()=>[...document.querySelectorAll('#view button,#view [data-action]')].filter(e=>e.getBoundingClientRect().height>0).length")
                f = f'{OUT}/{nombre}-{theme}.jpg'; await pg.screenshot(path=f, type='jpeg', quality=70, full_page=True)
                res['pantallas'].append({'foto': nombre, 'theme': theme, 'alto_px': h, 'alto_pantallas': round(h / 956, 2), 'botones': n, 'fotos': [os.path.basename(f)]})
            for st in range(1, 6):
                await estado('base', '')
                await pg.evaluate("n=>{wizOpen();wiz.step=n;render();window.scrollTo(0,0)}", st); await pg.wait_for_timeout(600)
                f = f'{OUT}/arma-tu-plan-paso{st}-{theme}.jpg'; await pg.screenshot(path=f, type='jpeg', quality=70, full_page=True)
                h = await pg.evaluate("()=>document.documentElement.scrollHeight")
                res['pantallas'].append({'foto': f'arma-tu-plan-paso{st}', 'theme': theme, 'alto_pantallas': round(h / 956, 2), 'fotos': [os.path.basename(f)]})
            await estado('base', "")
            await pg.evaluate("()=>{ask('¿Borrar este pago?','Borrar',true)}"); await pg.wait_for_timeout(500)
            f = f'{OUT}/confirmacion-ejemplo-{theme}.jpg'; await pg.screenshot(path=f, type='jpeg', quality=78)
            res['pantallas'].append({'foto': 'confirmacion-ejemplo', 'theme': theme, 'fotos': [os.path.basename(f)]})
            res['errores'].append({theme: errs[:10]})
            await ctx.close()
        await br.close()
    json.dump(res, open(f'{OUT}/inventario.json', 'w'), ensure_ascii=False, indent=1)
    malos = [h['foto'] for h in res['hojas'] if not h['abre'] and h.get('veredicto') != 'no se abre']
    otra = sorted({(h['foto'], h['abrio_otra']) for h in res['hojas'] if h.get('abrio_otra')})
    sit = sitios_del_codigo(SRC); vistos = {h.get('sitio') for h in res['hojas']}
    EXCLUIDOS = {s_: 'syncPair: pide el servidor del respaldo, apagado en la beta' for s_ in sit if s_ not in vistos and SYNCPAIR_LINEA and s_.startswith(SYNCPAIR_LINEA + ':')}
    sin = [s_ for s_ in sit if s_ not in vistos and s_ not in EXCLUIDOS]
    res['sitios'] = {'total': len(sit), 'cubiertos': len([s_ for s_ in sit if s_ in vistos]), 'excluidos': EXCLUIDOS, 'sin_cubrir': sin}
    json.dump(res, open(f'{OUT}/inventario.json', 'w'), ensure_ascii=False, indent=1)
    print('casos que abrieron OTRA función:', otra); print('sitios openSheet:', len(sit), '| sin cubrir:', sin, '| excluidos:', EXCLUIDOS)
    if otra or sin: malos = malos + ['(ver arriba)']
    print('funciones con openSheet en el código:', len(fns), '| confirmaciones ask():', asks)
    print('FALTAN en el inventario:', faltan); print('casos sin función en el código:', sobran); print('casos que no abrieron:', malos)
    print('errores de página:', res['errores'])
    if faltan or sobran or malos: sys.exit(1)
    print('OK: cada hoja del código tiene caso, foto y veredicto')
asyncio.run(main())
