"""t70-c05 · la forma de las cajitas del PRO (spec 6q.4 8 y 10, N3, 70-Q3, 70-Q4; 6m.2), con los datos de ejemplo de la app y el PRO prendido
desde la pantalla (Ajustes › Datos de ejemplo «base», Tu plata › «Anotá lo que gastás» › «Activar el PRO», el ingreso › «Cambiar» › «Por quincena»).
A 320, 375, 390 y 440 px, de día y de noche, en español y en inglés. Correrla con las dos letras (la del contenedor y FONTCONFIG_FILE=letra-angosta.conf).

  (a) La hoja del ingreso con la quincena: 4 cajitas en 2 × 2 («Cada mes», «Día de pago» arriba; «Del 1 al 15», «Aguinaldo» abajo), el mismo
      ancho en cada columna y ninguna a lo ancho. Control: sin la quincena (3 cajitas) el aguinaldo va a lo ancho, como en la v7.66.
  (b) La hoja «Por semana»: 2 × 2 parejo (las dos filas con las mismas columnas, ±1 px) y ningún rótulo en más de 2 renglones (el spec no
      deja 3). También con r < 0 («No alcanza por»: una fila de dos, de las mismas columnas) y con d < 7 («Hasta el {día}» ancha, 70-Q4).
  (c) Tu plata con el PRO y las hojas del PRO: nada fuera de la pantalla ni cortado; en Tu plata, cada pareja de cajitas con el mismo borde de
      arriba, el mismo alto y el mismo ancho (6q.4, regla de simetría).
  A 320 las cajitas van en columna (6m.2).
La escribió quien arregla (regla 12: lo dice _v770.py); los anchos esperados salen de la regla (2 × 2 parejo), no de la pantalla.
Falla con 0a2f2ed: (a) el aguinaldo va a lo ancho y «Del 1 al 15» sola; (b) la primera fila más angosta que la segunda (el dibujo de la esquina)
y «Te queda hoy» en 3 renglones.
"""
import datetime
from _v770 import solo_este, reloj_de, cargar_ejemplo, a_pestana, poner, est_pro

H = datetime.date(2026, 10, 20)
ANCHOS = [(320, 568), (375, 667), (390, 844), (440, 956)]

# las cajitas de una raíz, por grupo (.cajitas): caja, renglones del rótulo (por los renglones del texto, no por el alto: fitPairs le pone min-height)
CAJ = r"""(sel)=>{const root=document.querySelector(sel);if(!root)return null;
  const lines=e=>{if(!e)return 0;const r=document.createRange();r.selectNodeContents(e);const T=[];[...r.getClientRects()].forEach(x=>{if(x.width<1)return;if(!T.some(y=>Math.abs(y-x.top)<3))T.push(x.top);});return T.length;};
  return [...root.querySelectorAll('.cajitas')].filter(g=>g.offsetParent!==null).map(g=>{const G=g.getBoundingClientRect();
    return {id:g.id||'',l:+G.left.toFixed(1),r:+G.right.toFixed(1),w:+G.width.toFixed(1),
      c:[...g.children].filter(x=>x.classList.contains('cajita')).map(c=>{const R=c.getBoundingClientRect(),e=c.querySelector('.eyebrow');
        return {t:e?e.innerText.replace(/\s+/g,' ').trim():'',id:c.id||'',l:+R.left.toFixed(1),r:+R.right.toFixed(1),w:+R.width.toFixed(1),top:+R.top.toFixed(1),h:+R.height.toFixed(1),n:lines(e)};})};});}"""

# nada fuera de la pantalla ni cortado (como botonestest): todo lo que se ve dentro de la raíz, de lado; un elemento que recorta (overflow no
# visible) con contenido más ancho; un número, botón, rótulo o chip cuyo texto no cabe; texto de una cajita o de un botón que se sale de su caja
FUERA = r"""(sel)=>{const root=document.querySelector(sel);if(!root)return {falta:sel};const W=innerWidth,out={fuera:[],cortado:[],sale:[]};
  const vis=e=>{const s=getComputedStyle(e);if(s.display==='none'||s.visibility==='hidden')return false;const r=e.getBoundingClientRect();return r.width>0&&r.height>0;};
  const lab=e=>(e.id?'#'+e.id+' ':'')+e.tagName.toLowerCase()+'.'+[...e.classList].join('.')+' «'+(e.innerText||e.value||'').replace(/\s+/g,' ').trim().slice(0,40)+'»';
  root.querySelectorAll('*').forEach(e=>{if(!vis(e)||e.closest('[hidden],.sr'))return; /* .sr: solo para el lector de pantalla (recortado a 1 px a propósito) */const r=e.getBoundingClientRect();
    if(r.right>W+0.5||r.left<-0.5)out.fuera.push([lab(e),Math.round(r.left),Math.round(r.right)]);
    const s=getComputedStyle(e);if(s.overflowX!=='visible'&&e.scrollWidth>e.clientWidth+1&&e.tagName!=='TEXTAREA')out.cortado.push(lab(e));
    if(e.matches('.num,.btn,.chip,.eyebrow,strong,.rc-edit')&&e.scrollWidth>e.clientWidth+1)out.cortado.push(lab(e)+' '+e.scrollWidth+'>'+e.clientWidth);
    const box=e.matches('.cajita,.btn,.chip,.door,.row-btn')?e:null;
    if(box){const B=box.getBoundingClientRect(),rg=document.createRange();rg.selectNodeContents(box);[...rg.getClientRects()].forEach(x=>{if(x.width<1)return;if(x.right>B.right+0.5||x.left<B.left-0.5)out.sale.push([lab(box),Math.round(x.left),Math.round(x.right),Math.round(B.left),Math.round(B.right)]);});}});
  out.fuera=out.fuera.slice(0,8);out.cortado=[...new Set(out.cortado)].slice(0,8);out.sale=out.sale.slice(0,8);return out;}"""

HOJAS = [('pro', "shPro()"), ('porsemana', "shPxWeek()"), ('pegar', "shPaste()"), ('amano', "shHand()"), ('amano_noread', "shHand('pf_noread')"),
         ('gasto', "shGasto(window.__g1)"), ('gasto_sin', "shGasto(window.__g2)"), ('semana', "shWeek()"), ('quincena', "shQuin()"),
         ('ingreso', "shIng(false)"), ('ingreso_cambiar', "shIng(true)"), ('lobasico', "shEss()")]


def iguales(a, b, tol=1.0):
    return abs(a - b) <= tol


def en_columna(g):
    """A 320 (6m.2): todas las cajitas del grupo una debajo de la otra, a lo ancho del grupo."""
    c = g['c']
    return all(iguales(x['l'], g['l']) and iguales(x['w'], g['w']) for x in c) and all(c[i + 1]['top'] > c[i]['top'] + c[i]['h'] - 1 for i in range(len(c) - 1))


def fila_pareja(x, y, g):
    """Dos cajitas lado a lado: mismo borde de arriba, mismo alto, mismo ancho, y entre las dos llenan el grupo."""
    return (iguales(x['top'], y['top']) and iguales(x['h'], y['h']) and iguales(x['w'], y['w']) and iguales(x['l'], g['l']) and iguales(y['r'], g['r'])
            and y['l'] > x['r'])


def ok_ingreso(gs, W):
    g = next((g for g in gs or [] if g['id'] == 'ingCajitas'), None)
    if not g or len(g['c']) != 4:
        return False
    c = g['c']
    if W < 360:
        return en_columna(g)
    return (fila_pareja(c[0], c[1], g) and fila_pareja(c[2], c[3], g) and iguales(c[0]['w'], c[2]['w']) and iguales(c[1]['w'], c[3]['w'])
            and iguales(c[0]['l'], c[2]['l']) and iguales(c[1]['l'], c[3]['l']) and all(x['w'] < g['w'] * 0.6 for x in c)
            and [x['id'] for x in c] == ['ingMonth', 'ingPay', 'ingQ1', 'ingAgui'])


def ok_ingreso3(gs, W):
    g = next((g for g in gs or [] if g['id'] == 'ingCajitas'), None)
    if not g or len(g['c']) != 3:
        return False
    c = g['c']
    if W < 360:
        return en_columna(g)
    return fila_pareja(c[0], c[1], g) and iguales(c[2]['w'], g['w']) and iguales(c[2]['l'], g['l']) and c[2]['id'] == 'ingAgui'


def renglones_ok(gs):
    return all(x['n'] in (1, 2) for g in gs or [] for x in g['c'])


def ok_semana(gs, W, k):
    """k = 'normal' (2 × 2), 'short' (una fila de dos) o 'until' (una fila de dos y una ancha)."""
    if not gs:
        return False
    c = [x for g in gs for x in g['c']]
    n = {'normal': 4, 'short': 2, 'until': 3}[k]
    if len(c) != n or not renglones_ok(gs):
        return False
    if W < 360:
        return all(en_columna(g) for g in gs) and all(iguales(x['w'], gs[0]['w']) for x in c)
    g0 = gs[0]
    if not fila_pareja(c[0], c[1], g0):
        return False
    if k == 'normal':
        g1 = gs[1]
        return (fila_pareja(c[2], c[3], g1) and iguales(c[0]['w'], c[2]['w']) and iguales(c[1]['w'], c[3]['w']) and iguales(c[0]['l'], c[2]['l'])
                and iguales(c[1]['l'], c[3]['l']) and iguales(g0['w'], g1['w']))
    if k == 'until':
        g1 = gs[1]
        return iguales(c[2]['w'], g1['w']) and iguales(g0['w'], g1['w']) and iguales(g0['l'], g1['l'])
    return True


def ok_pares_vista(gs, W):
    """Tu plata: cada grupo de dos o más cajitas, por filas: misma arriba, mismo alto, mismo ancho (a 320, en columna)."""
    malos = []
    for g in gs or []:
        c = g['c']
        if len(c) < 2:
            continue
        if W < 360:
            if not en_columna(g):
                malos.append(g['id'] or [x['t'] for x in c])
            continue
        for i in range(0, len(c) - 1, 2):
            if not fila_pareja(c[i], c[i + 1], g):
                malos.append([x['t'] for x in c[i:i + 2]])
    return malos


def limpio(f):
    return f is not None and not f.get('falta') and not f['fuera'] and not f['cortado'] and not f['sale']


async def hoja(pg, js, ms=700):
    await pg.evaluate("()=>{if(typeof closeSheet==='function')closeSheet(true);}")
    await pg.wait_for_timeout(250)
    await pg.evaluate("()=>{" + js + "}")
    await pg.wait_for_timeout(ms)


async def caso(nueva):
    R = {}
    errs = []
    for lang in ('es', 'en'):
        for tema in ('light', 'dark'):
            for W, Hh in ANCHOS:
                p = f'{lang}-{tema}-{W}_'
                ctx, pg, e = await nueva(W, Hh, reloj=reloj_de(H), tema=tema, locale='en-US' if lang == 'en' else 'es-CR')
                errs += e
                await poner(pg, est_pro([], on=False, lang=lang, theme=tema))   # alguien que ya entró (sin PRO); después, los datos de ejemplo
                await cargar_ejemplo(pg, 'base')
                if not await pg.evaluate("()=>typeof shPro==='function'"):
                    R['ok_hay_pro'] = False; await ctx.close(); return R
                # el PRO, prendido desde la pantalla
                await a_pestana(pg, 'savings')
                await pg.click('#view [data-action=pf-pro]'); await pg.wait_for_timeout(650)
                await pg.click('#sheetBody [data-action=pf-toggle]'); await pg.wait_for_timeout(800)
                # la quincena, desde «Cambiar» del ingreso
                await hoja(pg, "shIng(true)")
                await pg.click('#sheetBody [data-action=pf-qm][data-v=q]'); await pg.wait_for_timeout(300)
                q1 = await pg.evaluate("()=>String(Math.round(S.salary*0.45))")
                await pg.fill('#sQ1', q1)
                await pg.click('#sheetBody [data-action=ing-save]'); await pg.wait_for_timeout(700)
                # el día de pago el 30 (d = 10: «Por semana»; el ejemplo trae otro) y dos gastos de hoy, uno con grupo y comercio y uno sin grupo (lo que dejan
                # «Pegar» o «Anotar a mano»), que juntos son el 25 % de lo que te queda: r > 0
                await pg.evaluate("()=>{closeSheet(true);S.payday=30;const f=freeCash();window.__g1=proAdd(Math.round(f*0.2),'gus','SODA LA ESQUINA','pegado').id;window.__g2=proAdd(Math.round(f*0.05),'','','mano').id;save();render();}")
                await pg.wait_for_timeout(700)
                est = await pg.evaluate("()=>({on:proOn(),ready:pfReady(),q:JSON.parse(JSON.stringify(S.pro.q)),box:proBox(),sal:S.salary,demo:S.demo,lang:S.lang,dark:document.documentElement.dataset.theme||matchMedia('(prefers-color-scheme: dark)').matches})")
                R[f'ok_{p}pro_prendido'] = est['on'] and est['ready'] and est['q']['on'] is True and est['box'] is not None and est['lang'] == lang
                R[f'info_{p}estado'] = {'box': est['box'], 'q': est['q'], 'demo': est['demo']}
                # (c) Tu plata con el PRO
                await pg.evaluate("()=>window.scrollTo(0,0)"); await pg.wait_for_timeout(300)
                f = await pg.evaluate(FUERA, '#view')
                R[f'ok_{p}c_tuplata'] = limpio(f)
                if not limpio(f):
                    R[f'info_{p}c_tuplata'] = f
                gv = await pg.evaluate(CAJ, '#view')
                mv = ok_pares_vista(gv, W)
                R[f'ok_{p}c_tuplata_pares'] = mv == [] and any(g['id'] == 'pfWkC' for g in gv) and any(len(g['c']) == 2 and g['c'][0]['id'] == 'pfQ1' for g in gv)
                if mv:
                    R[f'info_{p}c_tuplata_pares'] = mv
                # (c) las hojas del PRO
                for nom, js in HOJAS:
                    await hoja(pg, js)
                    f = await pg.evaluate(FUERA, '#sheet')
                    R[f'ok_{p}c_{nom}'] = limpio(f) and await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')")
                    if not limpio(f):
                        R[f'info_{p}c_{nom}'] = f
                    if nom == 'porsemana':
                        g = await pg.evaluate(CAJ, '#sheetBody')
                        R[f'ok_{p}b_porsemana'] = est['box']['k'] == 'week' and ok_semana(g, W, 'normal')
                        R[f'info_{p}b_porsemana'] = [[(x['t'], x['l'], x['w'], x['n']) for x in gg['c']] for gg in g]
                    if nom == 'ingreso':
                        g = await pg.evaluate(CAJ, '#sheetBody')
                        R[f'ok_{p}a_ingreso'] = ok_ingreso(g, W)
                        R[f'info_{p}a_ingreso'] = [[(x['t'], x['l'], x['w'], x['top']) for x in gg['c']] for gg in g]
                # control de (a): sin la quincena, 3 cajitas y el aguinaldo a lo ancho (la v7.66)
                await pg.evaluate("()=>{closeSheet(true);S.pro.q.on=false;save();render();}"); await pg.wait_for_timeout(400)
                await hoja(pg, "shIng(false)")
                g = await pg.evaluate(CAJ, '#sheetBody')
                R[f'ok_control_{p}a_ingreso_3'] = ok_ingreso3(g, W)
                await pg.evaluate("()=>{closeSheet(true);S.pro.q.on=true;save();render();}"); await pg.wait_for_timeout(300)
                # (b) con d < 7 (día de pago el 24: «Hasta el 24») y con r < 0 («No alcanza por»)
                old = await pg.evaluate("()=>S.payday")
                await pg.evaluate("()=>{S.payday=24;save();render();}"); await pg.wait_for_timeout(500)
                await hoja(pg, "shPxWeek()")
                bx = await pg.evaluate("()=>proBox()")
                g = await pg.evaluate(CAJ, '#sheetBody')
                f = await pg.evaluate(FUERA, '#sheet')
                R[f'ok_{p}b_porsemana_hastael'] = bx['k'] == 'until' and bx['d'] < 7 and ok_semana(g, W, 'until') and limpio(f)
                R[f'info_{p}b_porsemana_hastael'] = [[(x['t'], x['l'], x['w'], x['n']) for x in gg['c']] for gg in g]
                await pg.evaluate("(o)=>{closeSheet(true);S.payday=o;proAdd(Math.round(freeCash()+150000),'gus','TIENDA','mano');render();}", old)
                await pg.wait_for_timeout(500)
                await hoja(pg, "shPxWeek()")
                bx = await pg.evaluate("()=>proBox()")
                g = await pg.evaluate(CAJ, '#sheetBody')
                f = await pg.evaluate(FUERA, '#sheet')
                R[f'ok_{p}b_porsemana_noalcanza'] = bx['k'] == 'short' and ok_semana(g, W, 'short') and limpio(f)
                R[f'info_{p}b_porsemana_noalcanza'] = [[(x['t'], x['l'], x['w'], x['n']) for x in gg['c']] for gg in g]
                if not limpio(f):
                    R[f'info_{p}c_noalcanza'] = f
                await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(300)
                await pg.evaluate("()=>window.scrollTo(0,0)")
                f = await pg.evaluate(FUERA, '#view')
                R[f'ok_{p}c_tuplata_noalcanza'] = limpio(f)
                if not limpio(f):
                    R[f'info_{p}c_tuplata_noalcanza'] = f
                await ctx.close()
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('t70-c05', caso)
