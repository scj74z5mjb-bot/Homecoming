"""t13-hojas · revisor F6: las dos hojas nuevas (6t.2 b «¿De cuál {mes} es este pago?» y 6t.4 «¿Pagaste todo lo de {nombre} este mes?») a 320 px,
en inglés y de noche, no solo a 390 en español de día.

Combinaciones: 320 × ES/EN × día/noche y 390 × EN × noche. En cada una, con la hoja abierta:
  · dentro: ningún texto, botón ni cajita de la hoja se sale de la pantalla a lo ancho, y la página no se corre de lado;
  · sin cortar: ningún texto se sale de su caja (ni queda escondido por overflow);
  · calzan: las dos cajitas (.yv-which; en «¿Pagaste todo?» las .cajita) y los dos botones de .pa-btns, uno debajo del otro con el mismo borde
    izquierdo y el mismo ancho, o uno al lado del otro con la misma altura y el mismo alto (1 px de margen);
  · el idioma: cada frase de la hoja sale del diccionario en el idioma de la página (claves yv_which_*, save, pa_*), y la del otro idioma no.
Los textos se comparan con el diccionario de la app (I18N.es / I18N.en): el inglés lo escribió quien construye (6t.2 b y 6t.4 lo dejaban para
después); esta prueba mira que salga el del idioma de la página, no si está bien escrito (eso lo revisa una persona antes de la beta).
Con la v7.70.1 falla (no hay preguntas).
"""
import importlib.util, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7702 import base, ir, abrir_gasto, solo_este, cerrar_hoja, esperar  # noqa: E402

_s = importlib.util.spec_from_file_location('t11', os.path.join(os.path.dirname(os.path.abspath(__file__)), 't11-pagaste-todo.py'))
t11 = importlib.util.module_from_spec(_s); _s.loader.exec_module(t11)

R28 = '2026-10-28T10:00:00-06:00'
RITEVE = {'id': 'rv', 'name': 'Riteve', 'amount': 14500, 'month': 9}
COMBOS = [(320, 568, 'es', 'light'), (320, 568, 'es', 'dark'), (320, 568, 'en', 'light'), (320, 568, 'en', 'dark'), (390, 844, 'en', 'dark')]

MEDIR = r"""([cajSel, botSel])=>{const N=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const W=innerWidth,sh=document.getElementById('sheet');if(!sh||!sh.classList.contains('open'))return null;
  const R=e=>e.getBoundingClientRect(),vis=e=>{const r=R(e),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
  const desc=e=>(e.tagName+'.'+String(e.className||'').replace(/\s+/g,'.')+' «'+N(e.textContent).slice(0,40)+'»');
  const els=[...document.getElementById('sheetBody').querySelectorAll('*')].filter(e=>vis(e)&&N(e.textContent));
  const fuera=els.filter(e=>{const r=R(e);return r.left<-0.5||r.right>W+0.5}).map(e=>desc(e)+' '+Math.round(R(e).left)+'..'+Math.round(R(e).right));
  const cortado=[];const rg=document.createRange();
  for(const e of els){const q=getComputedStyle(e),r=R(e);
    if((q.overflowX!=='visible'||q.textOverflow==='ellipsis')&&e.scrollWidth>e.clientWidth+1){cortado.push(desc(e)+' scroll '+e.scrollWidth+'>'+e.clientWidth);continue;}
    for(const n of e.childNodes){if(n.nodeType!==3||!n.textContent.trim())continue;rg.selectNodeContents(n);
      for(const t of rg.getClientRects()){if(t.width<0.5)continue;if(t.left<r.left-1||t.right>r.right+1||t.top<r.top-1||t.bottom>r.bottom+1){cortado.push(desc(e)+' texto fuera');break;}}}}
  const par=sel=>sel?[...sh.querySelectorAll(sel)].filter(vis).map(e=>{const r=R(e);return [r.left,r.top,r.width,r.height].map(x=>Math.round(x*10)/10)}):[];
  return {ancho:W,scroll:Math.max(document.documentElement.scrollWidth,document.body.scrollWidth),hoja_scroll:[sh.scrollWidth,sh.clientWidth],
    fuera,cortado:[...new Set(cortado)],cajitas:par(cajSel),botones:par(botSel),texto:N(document.getElementById('sheetBody').textContent)}}"""


def calzan(rs):
    """Dos cajas que calzan: en columna (mismo borde izquierdo y mismo ancho) o en fila (mismo arriba y mismo alto)."""
    if len(rs) != 2:
        return False
    (l1, t1, w1, h1), (l2, t2, w2, h2) = rs
    return (abs(l1 - l2) <= 1 and abs(w1 - w2) <= 1) or (abs(t1 - t2) <= 1 and abs(h1 - h2) <= 1)


async def idioma(pg, texto, lang, claves, llenar):
    """Cada clave: el texto del idioma de la página está (con lo que va entre llaves cambiado, o partido en lo de antes y lo de después);
    el del otro idioma no está (si es distinto)."""
    D = await pg.evaluate("(ks)=>Object.fromEntries(ks.map(k=>[k,[(I18N.es||{})[k],(I18N.en||{})[k]]]))", claves)
    otro = 'en' if lang == 'es' else 'es'
    mal = []
    for k in claves:
        es_, en_ = D.get(k) or [None, None]
        s_, o_ = (es_, en_) if lang == 'es' else (en_, es_)
        if not s_:
            mal.append(f'{k}: no está en I18N.{lang}'); continue
        for a, b in llenar.items():
            s_ = s_.replace('{' + a + '}', b)
            o_ = (o_ or '').replace('{' + a + '}', b)
        partes = [x.strip() for x in re.split(r'\{\w+\}', s_) if x.strip()]
        if not all(p in texto for p in partes):
            mal.append(f'{k}: falta «{s_}»')
        if o_ and o_ == s_:   # la misma frase en los dos idiomas: no está traducida (estas claves son todas distintas en ES y EN)
            mal.append(f'{k}: igual en es y en «{s_}»')
        if o_ and o_ != s_:
            po = [x.strip() for x in re.split(r'\{\w+\}', o_) if x.strip()]
            if po and all(p in texto for p in po):
                mal.append(f'{k}: está en {otro} «{o_}»')
    return mal


async def revisar(R, k, pg, lang, caj, bot, claves, llenar):
    M = await pg.evaluate(MEDIR, [caj, bot])
    if not M:
        R[f'ok_{k}_hoja_abierta'] = False
        return
    R[f'info_{k}_medidas'] = {x: M[x] for x in ('ancho', 'scroll', 'hoja_scroll', 'fuera', 'cortado', 'cajitas', 'botones')}
    R[f'ok_{k}_dentro'] = not M['fuera'] and M['scroll'] <= M['ancho'] + 0.5 and M['hoja_scroll'][0] <= M['hoja_scroll'][1] + 1
    R[f'ok_{k}_sin_cortar'] = not M['cortado']
    R[f'ok_{k}_cajitas_calzan'] = calzan(M['cajitas'])
    if bot:
        R[f'ok_{k}_botones_calzan'] = calzan(M['botones'])
    mal = await idioma(pg, M['texto'], lang, claves, llenar)
    R[f'info_{k}_idioma'] = mal
    R[f'ok_{k}_textos_del_idioma'] = not mal


async def caso(nueva):
    R = {}
    for W, H, lang, tema in COMBOS:
        c = f'{W}_{lang}_{"noche" if tema == "dark" else "dia"}'
        # «¿De cuál setiembre es este pago?»: Riteve sin pagar, 28 oct (en la gracia), «Ya lo pagué»
        est = base(yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}, dict(RITEVE)], lang=lang, theme=tema)
        ctx, pg, errs = await nueva(W, H, est=est, tema=tema, reloj=R28)
        await ir(pg, 'savings')
        await abrir_gasto(pg, 'rv')
        b = pg.locator('#sheet [data-action=yearly-paid][data-id="rv"]')
        if await b.count():
            await b.click(); await esperar(pg, 500)
        R[f'ok_{c}_cual_sale'] = await pg.locator('#sheet .yv-which').count() == 2
        # {month} no se llena: se busca lo de antes y lo de después (el nombre del mes lo pone la app, como en el resto de la hoja)
        await revisar(R, f'{c}_cual', pg, lang, '.yv-which', None,
                      ['yv_which_q', 'yv_which_prev', 'yv_which_prev_s', 'yv_which_next', 'yv_which_next_s', 'save'], {})
        R[f'errores_{c}_cual'] = errs
        await ctx.close()
        # «¿Pagaste todo lo de Tarjeta B este mes?»: el pago de ₡20,000 de t11 a
        est = t11.est3()
        est.update(lang=lang, theme=tema)
        ctx, pg, errs = await nueva(W, H, est=est, tema=tema, reloj=R28)
        q = await t11.pagar(pg, 'y', 20000)
        R[f'ok_{c}_pagaste_sale'] = bool(q) and await pg.locator('#sheet .pa-btns').count() == 1
        await revisar(R, f'{c}_pagaste', pg, lang, '#sheet .cajita', '#sheet .pa-btns button',
                      ['pa_q', 'pa_plan', 'pa_paid', 'pa_yes', 'pa_no', 'pa_line'], {'name': 'Tarjeta B', 'amount': '₡25,000'})
        await cerrar_hoja(pg)
        R[f'errores_{c}_pagaste'] = errs
        await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t13-hojas', caso)
