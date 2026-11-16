"""c08-pantalla · 6u.6 «Pantalla»: a 440, 390, 360 y 320, de día y de noche, con BG_ARRIBA en los dos valores (y, con `FONTCONFIG_FILE=$PWD/letra-angosta.conf`
desde pruebas/, con la otra letra). «Ninguna cajita cortada y las parejas del mismo alto.»

En cada combinación se dibuja Tu plata con tres estados (nombres de 30 letras y un grupo pasado; montos de 8 cifras; B0) y se mide:
  · la página no se mueve de lado (scrollWidth ≤ ancho) y la tarjeta cabe entre los bordes de la pantalla
  · las 5 cajitas y la sexta («Lo básico al mes · {M} · Cambiar montos y colores») caben en la tarjeta, no se pisan, y nada de adentro se sale ni queda
    recortado (un nombre con «…» se anota aparte: el spec no pide que se vea entero)
  · las parejas del mismo alto: las cajitas de una misma fila de la cuadrícula miden igual (±1 px); lo mismo las dos cajitas de #mnTop
  · 2 × 3: a 440, 390 y 360 son dos columnas y tres filas; a 320 el spec dice «se mide si caben 2 columnas», así que se anota cuántas hay
  · el número grande de la tarjeta, «Otros» y la fila de G caben en una línea o se parten sin salirse (6ad.3, v7.87: también en B0, que ahora tiene número)
  · la tarjeta va donde dice BG_ARRIBA (pos_ok) y todos los números siguen siendo los del modelo
  · de noche, el texto de cada cajita se distingue de su fondo (≥ 3:1 en el mayor contraste de lo que hay adentro; piso suave: el spec no da una cifra)
Con la v7.70.4 falla: «bgState no existe».
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import aplicar_estado, revisar  # noqa: E402

ANCHOS = [(440, 956), (390, 844), (360, 780), (320, 568)]
LARGOS = {'casa': 'Casa de la abuela y los primos', 'comida': 'Comida del súper y la feria XX', 'pasajes': 'Pasajes, gasolina y parqueos ZZ',
          'familia': 'Familia, salud y medicinas...', 'gustos': 'Gustitos, salidas y regalitos...'}
LARGOS = {k: v[:30] for k, v in LARGOS.items()}

GEOM_JS = r"""(f_ess)=>{const N=s=>String(s==null?'':s).replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};
  const vis=e=>{if(!e)return false;const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
  const bc=document.getElementById('bgCard');const o={ancho:innerWidth,alto_doc:document.documentElement.scrollHeight,scroll:Math.max(document.documentElement.scrollWidth,document.body.scrollWidth)};
  if(!bc){o.card=null;return o}
  // v8, fila 35 (spec 6v8.1): la tarjeta sale de la pantalla (.tp-fuera) salvo en el recorrido del PRO; se mide como se ve ahí y se vuelve a esconder.
  // Lo que ve la persona fuera del recorrido (la hoja «Lo básico») lo exige leer() de _v780.py (out.copia) en cada estado de revisar()
  const v8f=bc.classList.contains('tp-fuera');if(v8f)bc.classList.remove('tp-fuera');o.v8fuera=v8f;
  o.card=R(bc);const cs=[...bc.querySelectorAll('[data-g]')];
  // v8 (v8/css/01-corredor.css:133-134, spec 6v8.1): dentro de la hoja de la pestaña las cajitas van en filas de borde a borde, una debajo de otra
  o.corredor=!!bc.closest('.cr-hoja');
  const cajas=cs.map(c=>({id:c.getAttribute('data-g'),r:R(c),tag:'g'}));
  // la sexta: el elemento más chico que tiene «Lo básico al mes» y no es una de las cinco ni las contiene
  // sin mayúsculas: la v8 pone los rótulos en mayúscula con CSS (6v8.4) y innerText los devuelve así («LO BÁSICO AL MES»)
  const fe=f_ess.toLocaleLowerCase('es');
  const todos=[...bc.querySelectorAll('*')].filter(e=>vis(e)&&!cs.some(c=>c===e||c.contains(e))&&!e.contains(cs[0])&&N(e.innerText).toLocaleLowerCase('es').includes(fe));
  const chico=todos.filter(e=>!todos.some(o2=>o2!==e&&e.contains(o2)))[0];
  // el hijo directo del contenedor de las cajitas que la contiene (si existe)
  let sexta=null;if(chico){let e=chico;const par=cs[0]?cs[0].parentElement:null;while(e&&e.parentElement&&e.parentElement!==par&&e!==bc)e=e.parentElement;sexta=(e&&e!==bc)?e:chico}
  if(sexta)cajas.push({id:'sexta',r:R(sexta),tag:'sexta',botonera:!!sexta.closest('button,[role=button],[data-action]')});
  o.cajas=cajas;
  const recortes=[];
  const revisar_caja=(el,id)=>{const rr=el.getBoundingClientRect();for(const e of [el,...el.querySelectorAll('*')]){if(!vis(e))continue;const r=e.getBoundingClientRect();
    if(r.left<rr.left-.75||r.right>rr.right+.75||r.top<rr.top-.75||r.bottom>rr.bottom+.75)recortes.push({id,tipo:'sale',que:e.tagName+':'+N(e.textContent).slice(0,24)});
    if(N(e.textContent)!==''){const q=getComputedStyle(e);const ancho=e.scrollWidth>e.clientWidth+1,alto=e.scrollHeight>e.clientHeight+1&&q.overflow!=='visible'&&q.overflowY!=='visible';
      if(ancho&&q.overflow!=='visible'||ancho&&q.overflowX!=='visible')recortes.push({id,tipo:q.textOverflow==='ellipsis'?'elipsis':'recortado',que:e.tagName+':'+N(e.textContent).slice(0,24)});
      if(alto)recortes.push({id,tipo:'recortado',que:'alto '+e.tagName+':'+N(e.textContent).slice(0,24)})}}};
  cs.forEach(c=>revisar_caja(c,c.getAttribute('data-g')));if(sexta)revisar_caja(sexta,'sexta');
  o.recortes=recortes;
  const ot=document.getElementById('bgOther');if(ot){revisar_caja(ot,'otros');o.otros={r:R(ot),texto:N(ot.innerText)}}
  o.recortes=recortes;
  const big=bc.querySelector('.big');o.big=big?{r:R(big),lineas:Math.round(big.getBoundingClientRect().height/parseFloat(getComputedStyle(big).lineHeight||'1')||0),sc:big.scrollWidth,cl:big.clientWidth,texto:N(big.textContent)}:null;
  const bm=document.getElementById('bgMore');o.bgMore=bm?{r:R(bm),sc:bm.scrollWidth,cl:bm.clientWidth}:null;
  const mt=document.getElementById('mnTop');o.mnTop=mt?[...mt.querySelectorAll('.cajita')].filter(vis).map(c=>({r:R(c),eb:N((c.querySelector('.eyebrow')||{}).textContent)})):[];
  // contraste de cada cajita: color del texto contra el fondo opaco más cercano (alfa compuesta con lo de atrás)
  const pix=css=>{const d=document.createElement('canvas').getContext('2d');d.fillStyle='#000';d.fillStyle=css;const c=d.fillStyle;return c};
  const rgba=css=>{const m=css.match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(',').map(x=>parseFloat(x));return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}};
  const fondoDe=e=>{let a=[];for(let x=e;x;x=x.parentElement){const c=rgba(getComputedStyle(x).backgroundColor);if(c&&c.a>0){a.push(c);if(c.a>=.99)break}}
    let base={r:255,g:255,b:255};if(!a.length||a[a.length-1].a<.99){base=document.documentElement.classList.contains('light')?{r:255,g:255,b:255}:{r:0,g:0,b:0}}
    for(let i=a.length-1;i>=0;i--){const c=a[i];base={r:c.r*c.a+base.r*(1-c.a),g:c.g*c.a+base.g*(1-c.a),b:c.b*c.a+base.b*(1-c.a)}}return base};
  const lum=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c.r)+.7152*f(c.g)+.0722*f(c.b)};
  const contraste=(a,b)=>{const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
  o.contraste=cs.map(c=>{const bg=fondoDe(c);let peor=99;for(const e of [c,...c.querySelectorAll('*')]){if(!vis(e))continue;const t=[...e.childNodes].filter(n=>n.nodeType===3&&N(n.textContent)!=='');if(!t.length)continue;
      const q=rgba(getComputedStyle(e).color);if(!q)continue;const fg={r:q.r*q.a+bg.r*(1-q.a),g:q.g*q.a+bg.g*(1-q.a),b:q.b*q.a+bg.b*(1-q.a)};peor=Math.min(peor,contraste(fg,bg))}
      return {id:c.getAttribute('data-g'),peor:Math.round(peor*100)/100}});
  if(v8f)bc.classList.add('tp-fuera');
  return o}"""


def filas_de(cajas):
    """Agrupa las cajitas por fila (mismo borde de arriba, 3 px de margen) y devuelve [[caja, ...], ...] de arriba abajo."""
    fs = []
    for c in sorted(cajas, key=lambda c: (round(c['r'][1]), c['r'][0])):
        for f in fs:
            if abs(f[0]['r'][1] - c['r'][1]) <= 3:
                f.append(c); break
        else:
            fs.append([c])
    return fs


def mide(dif, g, W, e, arriba=None, B0=False):
    """Las reglas de forma de 6u.6 sobre lo que dio GEOM_JS."""
    # con is_mobile el navegador agranda la ventana (innerWidth) para que quepa lo ancho: se mide contra el ancho del teléfono, W
    dif.verifica('hscroll', g['scroll'] <= W + 1 and g['ancho'] <= W + 1, lambda: f"{e}la página se mueve de lado: scrollWidth {g['scroll']}, ventana {g['ancho']} > {W}")
    if g['card'] is None:
        dif.mal('tarjeta', f'{e}no hay #bgCard')
        return
    c = g['card']
    dif.verifica('tarjeta', c[0] >= -.5 and c[2] <= W + .5, lambda: f"{e}la tarjeta se sale de la pantalla: {c} en {W}")
    if B0:
        # 6ad.2 y 6ad.3 (cambia 80-Q6): la tarjeta B0 ya no es solo la puerta; tiene el número grande X = ess − Sg y, con G > 0, la fila de G en
        # «Tu mes»: tampoco se cortan ni se salen. Sin cajitas: lo de las cajitas no se mide aquí.
        dif.verifica('numero', bool(g.get('big')), f'{e}B0 sin número grande (6ad.3)')
        numero_y_fila_g(dif, g, c, e)
        return
    cajas = g.get('cajas') or []
    dif.verifica('cajas', len([x for x in cajas if x['tag'] == 'g']) == 5, lambda: f"{e}no hay 5 cajitas [data-g]: {len(cajas)}")
    dif.verifica('cajas', any(x['tag'] == 'sexta' for x in cajas), f'{e}no se encontró la sexta cajita «Lo básico al mes»')
    for x in cajas:
        r = x['r']
        dif.verifica('cajas', r[0] >= c[0] - .5 and r[2] <= c[2] + .5 and r[1] >= c[1] - .5 and r[3] <= c[3] + .5, lambda: f"{e}la cajita {x['id']} se sale de la tarjeta: {r} vs {c}")
        dif.verifica('cajas', r[2] - r[0] >= 80 and r[3] - r[1] >= 44, lambda: f"{e}la cajita {x['id']} es muy chica: {r[2]-r[0]:.0f} × {r[3]-r[1]:.0f}")
    for i, a in enumerate(cajas):
        for b in cajas[i + 1:]:
            ra, rb = a['r'], b['r']
            solapa = min(ra[2], rb[2]) - max(ra[0], rb[0]) > 1 and min(ra[3], rb[3]) - max(ra[1], rb[1]) > 1
            dif.verifica('cajas', not solapa, lambda: f"{e}las cajitas {a['id']} y {b['id']} se pisan: {ra} {rb}")
    graves = [x for x in g['recortes'] if x['tipo'] in ('sale', 'recortado')]
    dif.verifica('recortes', not graves, lambda: f"{e}algo se sale o queda cortado: {graves[:3]}")
    fs = filas_de(cajas)
    for f in fs:
        hs = [x['r'][3] - x['r'][1] for x in f]
        dif.verifica('parejas', max(hs) - min(hs) <= 1.01, lambda: f"{e}las cajitas de una fila miden distinto: {[(x['id'], round(h, 1)) for x, h in zip(f, hs)]}")
    cols = max(len(f) for f in fs) if fs else 0
    if g.get('corredor'):
        # v8: una columna, las seis cajitas en seis filas, cada una del ancho de la tarjeta (menos su relleno)
        anchos = [x['r'][2] - x['r'][0] for x in cajas]
        dif.verifica('dos_columnas', cols == 1 and len(fs) == 6 and anchos and max(anchos) - min(anchos) <= 1.01,
                     lambda: f"{e}v8 (corredor): a {W} px no son 6 filas de una cajita del mismo ancho: {len(fs)} filas, hasta {cols} por fila, anchos {[round(a) for a in anchos]}")
    elif W >= 360:
        dif.verifica('dos_columnas', cols == 2 and len(fs) == 3, lambda: f"{e}a {W} px no es 2 × 3: {len(fs)} filas, hasta {cols} por fila")
    # las dos cajitas de #mnTop (Por día y lo suyo) también del mismo alto cuando están en una fila
    for f in filas_de([{'id': t['eb'], 'r': t['r']} for t in g['mnTop']]):
        hs = [x['r'][3] - x['r'][1] for x in f]
        dif.verifica('parejas_arriba', max(hs) - min(hs) <= 1.01, lambda: f"{e}las cajitas de #mnTop miden distinto: {[(x['id'], round(h, 1)) for x, h in zip(f, hs)]}")
    numero_y_fila_g(dif, g, c, e)


def numero_y_fila_g(dif, g, c, e):
    """El número grande de la tarjeta y la fila de G no se cortan (con grupos y, desde 6ad.3, también en B0)."""
    if g.get('big'):
        dif.verifica('numero', g['big']['sc'] <= g['big']['cl'] + 1, lambda: f"{e}el número grande de la tarjeta se corta: {g['big']}")
        dif.verifica('numero', g['big']['r'][0] >= c[0] - .5 and g['big']['r'][2] <= c[2] + .5, lambda: f"{e}el número grande se sale de la tarjeta")
    if g.get('bgMore'):
        dif.verifica('numero', g['bgMore']['sc'] <= g['bgMore']['cl'] + 1, lambda: f"{e}la fila de G se corta: {g['bgMore']}")


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=est_base(grp=grp_de(MAQUETA_A)), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState', 'BG_ARRIBA')):
        R['errores'] = errs
        return R
    await ctx.close()

    # los tres estados
    grande = {i: 12345678 + 111111 * j for j, i in enumerate(IDS)}
    suma_g = sum(grande.values())
    gastos_chicos = gastos_de({'casa': 150000, 'comida': 99500, 'pasajes': 12000, 'familia': 0, 'gustos': 108900}, '2026-10-26')
    gastos_chicos += [gasto(90, '2026-10-27', 50000, OTROS, 'x'), gasto(91, '2026-10-27', 21000, OTROS, 'y')]
    gastos_g = gastos_de({'casa': 13000000, 'comida': 2000000, 'pasajes': 12581189, 'familia': 400000, 'gustos': 15000000}, '2026-10-26') + [gasto(92, '2026-10-27', 5000000, OTROS, 'z')]
    estados = {
        'largos': lambda: est_base(grp=grp_de({'casa': 200000, 'comida': 130000, 'pasajes': 40000, 'familia': 52000, 'gustos': 98900}, nombres=LARGOS),
                                   gastos=gastos_chicos, essentials=520900),
        'enorme': lambda: est_base(grp=grp_de(grande, nombres=LARGOS), gastos=gastos_g, essentials=suma_g, salary=150000000,
                                   fund={'balance': 0, 'monthly': 100000}),
        'b0': lambda: est_base(grp=None, gastos=gastos_chicos),
    }
    combos = []
    for (W, H) in ANCHOS:
        for tema in ('light', 'dark'):
            for arriba in (False, True):
                combos.append((W, H, tema, arriba, 'es'))
    for W, H in ((320, 568), (390, 844)):
        for tema in ('light', 'dark'):
            for arriba in (False, True):
                combos.append((W, H, tema, arriba, 'en'))
    malos, hechos, elipsis, cols320, contrastes = [], 0, set(), set(), []
    dif_total = Dif()
    for (W, H, tema, arriba, lang) in combos:
        est0 = est_base(grp=grp_de(MAQUETA_A))
        est0['lang'] = lang
        ctx, pg, pe = await nueva(W, H, est=est0, tema=tema, arriba=arriba, lang=lang)
        for nombre, fn in estados.items():
            est = fn(); est['lang'] = lang; est['theme'] = tema
            e = f'[{W} {tema} {"arriba" if arriba else "abajo"} {lang} {nombre}] '
            dif, m, rd = await revisar(pg, est, RELOJ, D, etiqueta=e, arriba=arriba)
            await pg.evaluate("()=>window.scrollTo(0,0)")
            g = await pg.evaluate(GEOM_JS, tx(D, lang, 'f_ess'))
            mide(dif, g, W, e, arriba, B0=(nombre == 'b0'))
            if nombre != 'b0' and g.get('cajas'):
                elipsis.update(x['id'] + ':' + str(W) for x in g['recortes'] if x['tipo'] == 'elipsis')
                if W == 320:
                    cols320.add(max(len(f) for f in filas_de(g['cajas'])))
                if tema == 'dark':
                    contrastes.extend((e, c) for c in g['contraste'])
            hechos += 1
            for asp, lst in dif.d.items():
                for x in lst[:2]:
                    malos.append((asp, x))
                dif_total.d.setdefault(asp, []).extend(lst[:2])
        errs.extend(pe)
        await ctx.close()
    R['info_combinaciones'] = len(combos)
    R['info_pantallas_medidas'] = hechos
    R['info_columnas_a_320'] = sorted(cols320)
    R['info_nombres_con_elipsis_(el_spec_no_dice)'] = sorted(elipsis)[:10]
    pobres = [(e, c) for e, c in contrastes if c['peor'] < 3]
    R['info_contraste_noche_peor'] = min([c['peor'] for _, c in contrastes] or [0])
    R['ok_noche_texto_se_distingue_del_fondo'] = not pobres
    if pobres:
        R['info_noche_contraste_bajo'] = [f"{e}{c['id']} {c['peor']}" for e, c in pobres[:4]]
    for asp in ['bgState', 'queda', 'pordia', 'hoy', 'tumes', 'tarjeta', 'cajitas', 'barras', 'colores', 'otros', 'posicion', 'hscroll', 'cajas', 'recortes', 'parejas',
                'dos_columnas', 'parejas_arriba', 'numero']:
        R[f'ok_{asp}'] = asp not in dif_total.d
        if asp in dif_total.d:
            R[f'info_{asp}_primeras'] = [str(x) for x in dif_total.d[asp][:3]]
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('c08-pantalla', caso)
