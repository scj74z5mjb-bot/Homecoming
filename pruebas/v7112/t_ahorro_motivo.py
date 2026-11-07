"""v7112/t_ahorro_motivo.py · spec 6bk.3 (Wilmer eligió T, 7 nov 08:59:28Z): cuando la regla de 6bz.7 no da monto, la hoja «¿Querés ahorrar?
Acá te ayudo» dice por qué, debajo de la fila 1, en vez de quedar sin acción.

Regla 12: se escribe desde el texto de 6bk.3 y de 6bz.7 (que 6bk.3 cita), sin copiar savSug. Los montos esperados salen de la TABLA de 6bz.7
(e, f, m, D de cada ejemplo) y de una función propia, `motivo()`, que aplica la regla del spec; no de variables de la app. De la app se usa
lo que ya usaban v7111/q_ahorro.py y v6bz/ahorrar.py para LLEGAR (loadDemo, la fila cah_h de Progreso) y para LEER (#sheet, #sheetBody,
#cahWhy, que nombra el spec). Los textos se copian del spec (6bk.3, «Textos nuevos»).

Casos (cada uno a 440 × 956 y 320 × 568, día y noche, ES y EN = 8 combinaciones; T_COMBOS=320_dark_en elige):
  ok      «Tarjeta, préstamo y carro» (base: e 800,000 · f 1,800,000 · m 60,000 · D 101,292 → S 50,000 ≤ m): #cahWhy con cah_ok y ₡60,000
          (el mismo número de la fila 1), entre la fila 1 y la 2, sin botón; NO sale la sugerencia (ni botón «Apartar», ni «Te sugiero»), ni cah_no
  no      «Pago apretado» (tight: e 450,000 · f 0 · m 0 · D −43,000 → S 0 < ₡1,000): botón suave de borde a borde con cah_no y, abajo, cah_no_go y «›»;
          sin sugerencia; al tocarlo se cierra la hoja y queda la pestaña Tu plata con «Lo que te queda» a la vista
  done    la base con el ahorro en 3 × lo básico (f = 2,400,000): cah_done, sin botón, ni cah_ok ni sugerencia (f ≥ 3e gana a m ≥ S)
  sugiere «Muchas deudas pequeñas» (small: e 480,000 · f 40,000 · m 10,000 · D 103,333 → S 51,000): «Te sugiero subir a ₡51,000 al mes»,
          NO sale #cahWhy ni cah_ok / cah_no / cah_done
  sinbasico  lo básico en 0 (6bk.3 punto 4, «como hoy»): no sale #cahWhy
  · ok_*_cabe  nada se sale de la pantalla ni de la hoja: #cahWhy y lo que tiene dentro caben en el ancho del contenido de la hoja y de la
               pantalla (a 320 también)
  · ok_*_sin_errores  ni errores de consola ni pageerror
  · ok_control_*  los datos del ejemplo son los de la tabla y la regla propia da el motivo esperado (para que la prueba no pase por casualidad)
Falla con la v7.111 (2a312312: no hay #cahWhy). Solo Chromium; no comprobado en iPhone.

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP=carpeta-de-la-app python v7112/t_ahorro_motivo.py        (sin APP: ../app)     SOLO=ok|no|done|sugiere|sinbasico · T_COMBOS=…
"""
import os, sys, math

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v6bz'))
import sugerir as G  # noqa: E402  (demo(), abrir_ahorrar(), datos(), leer_hoy(), RELOJ y la tabla FIJOS)
import ahorrar as A  # noqa: E402
from _v7100 import abrir, norm, ok, correr, combos  # noqa: E402
from _comun import esperar  # noqa: E402

TAM = [(440, 956), (320, 568)]
TEMAS = ['light', 'dark']
FJ = G.FIJOS   # la tabla de 6bz.7

# Textos de 6bk.3 («Textos nuevos (ES / EN)») y los que ya existían (6bj.4 y 6bz.7)
TX = {
    'es': {'cah_ok': 'Vas bien: ya apartás {amt} al mes', 'cah_no': 'Este mes no alcanza para apartar', 'cah_no_go': 'Mirá Tu plata',
           'cah_done': 'Ya tenés tres meses de lo básico', 'cah_sug1': 'Te sugiero subir a {amt} al mes', 'sug_raiz': 'Te sugiero',
           'ob_back': 'Atrás', 'apartar': 'Apartar', 'tab': 'Tu plata', 'queda': 'Lo que te queda'},
    'en': {'cah_ok': "You're on track: you set aside {amt} a month", 'cah_no': 'Nothing left to set aside this month', 'cah_no_go': 'See Money',
           'cah_done': 'You already have three months of your essentials', 'cah_sug1': 'I suggest going up to {amt} a month', 'sug_raiz': 'I suggest',
           'ob_back': 'Back', 'apartar': 'Set aside', 'tab': 'Money', 'queda': 'What you have left'},
}


def motivo(e, f, m, D, cur='₡'):
    """6bk.3 + 6bz.7, escrito aparte de la app. Devuelve 'sugiere' | 'ok' | 'no' | 'done' | None (sin lo básico)."""
    if not e > 0:
        return None
    if f >= 3 * e - 0.005:
        return 'done'
    U = 1000 if cur == '₡' else 1
    B = math.ceil(e / 6 / U) * U
    T = math.floor(max(0, D) * 0.5 / U) * U
    S = min(B, T)
    if S < U:
        return 'no'
    if m >= S:
        return 'ok'
    return 'sugiere'


MIRA_JS = "(X)=>{" + A.N_JS + r"""
  const sb=document.getElementById('sheetBody'),sh=document.getElementById('sheet');if(!sb||!sh)return {abierta:false};
  const W=innerWidth,why=sb.querySelector('#cahWhy'),all=[...sb.querySelectorAll('*')].filter(vis);
  const hondo=pred=>all.filter(e=>pred(N(e.textContent))&&![...e.children].some(c=>pred(N(c.textContent))));
  const clic='button,[role=button]';
  const btns=[...sb.querySelectorAll(clic)].filter(e=>vis(e)&&!e.parentElement.closest(clic));
  const lab=t=>{const c=hondo(x=>x.includes(N(t)));return c[0]?R(c[0]):null};
  const cs=getComputedStyle(sb),cl=sb.getBoundingClientRect();
  const cont={l:cl.left+parseFloat(cs.paddingLeft)+parseFloat(cs.borderLeftWidth),r:cl.right-parseFloat(cs.paddingRight)-parseFloat(cs.borderRightWidth)};
  const hr=sh.getBoundingClientRect();
  let wy=null;
  if(why){const hijos=[why,...why.querySelectorAll('*')].filter(vis);
    const fuera=hijos.filter(e=>{const r=e.getBoundingClientRect();return r.left<cont.l-1||r.right>cont.r+1||r.left<-0.5||r.right>W+0.5}).map(e=>e.tagName+'.'+String(e.className).slice(0,20));
    const anchoDesb=hijos.filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.tagName+'.'+String(e.className).slice(0,20));
    const b=why.querySelector(clic),sm=why.querySelector('small'),ch=[...why.querySelectorAll('*')].filter(e=>vis(e)&&N(e.textContent)==='›').pop();
    wy={r:R(why),txt:N(why.textContent),nbtn:why.querySelectorAll(clic).length,fuera,anchoDesb,
        b:b?{r:R(b),bg:getComputedStyle(b).backgroundColor,txt:N(b.textContent)}:null,sm:sm?{r:R(sm),txt:N(sm.textContent)}:null,ch:ch?R(ch):null,
        noscroll:why.scrollWidth<=why.clientWidth+1}}
  const atras=btns.filter(b=>N(b.textContent)===N(X.back))[0];
  const sug=hondo(t=>t.startsWith(N(X.sug)));
  const btnSug=btns.filter(b=>N(b.textContent).includes(N(X.sug))||new RegExp('^'+X.apartar+' ').test(N(b.textContent)));
  const txtEn=t=>hondo(x=>x.includes(N(t))).length;
  return {abierta:sh.classList.contains('open'),W,cont,sheet:R(sh),why:wy,hay_cahSug:!!sb.querySelector('#cahSug,[data-action=cah-sug]'),
    sug:sug.map(e=>N(e.textContent).slice(0,90)),btnSug:btnSug.map(b=>N(b.textContent).slice(0,60)),
    ok:txtEn(X.ok),no:txtEn(X.no),done:txtEn(X.done),sugTxt:txtEn(X.sugLinea),
    l1:lab(X.l1),l2:lab(X.l2),l1txt:(hondo(x=>x.includes(N(X.l1)))[0]||{}).textContent||'',
    fila1:N(((sb.querySelector('#cahRows')||{}).firstElementChild||{}).textContent||''),
    atrasBg:atras?getComputedStyle(atras).backgroundColor:null,
    desb:[sb,...sb.querySelectorAll('*')].filter(e=>vis(e)).filter(e=>{const r=e.getBoundingClientRect();return r.left<-0.5||r.right>W+0.5}).length}}"""

DESPUES_JS = "()=>{" + A.N_JS + r"""
  const a=document.querySelector('#nav [aria-current]'),sh=document.getElementById('sheet');
  return {tab:typeof tab!=='undefined'?tab:null,activa:a?N(a.textContent):null,activaTab:a?a.getAttribute('data-tab'):null,hoja:!!sh&&sh.classList.contains('open'),
    scrollY:scrollY,H:innerHeight}}"""


def X_de(lang, cur, m, A_):
    T, T0 = TX[lang], A.TX[lang]
    return {'ok': T['cah_ok'].replace('{amt}', A.din(m, cur)), 'no': T['cah_no'], 'done': T['cah_done'], 'back': T['ob_back'],
            'sug': T['sug_raiz'], 'apartar': T['apartar'], 'sugLinea': T['cah_sug1'].split('{amt}')[0],
            'l1': T0['cah_1'], 'l2': T0['cah_2']}


async def queda_a_la_vista(pg, lang):
    """«Lo que te queda» (mn_left_eb) está en la pantalla, no tapado por las pestañas."""
    return await pg.evaluate("""(txt)=>{const N=s=>(s||'').replace(/\\s+/g,' ').trim();
      const e=[...document.querySelectorAll('#view *')].filter(x=>N(x.textContent).includes(txt)&&![...x.children].some(c=>N(c.textContent).includes(txt)))[0];
      if(!e)return {hay:false};const r=e.getBoundingClientRect(),nav=document.querySelector('.tabs').getBoundingClientRect();
      return {hay:true,t:r.top,b:r.bottom,navT:nav.top,visible:r.top>=0&&r.bottom<=nav.top+1}}""", TX[lang]['queda'])


CASOS = {
    'ok':        dict(demo='base',  ajuste='',                              esperado='ok'),
    'no':        dict(demo='tight', ajuste='',                              esperado='no'),
    'done':      dict(demo='base',  ajuste='S.fund.balance=S.essentials*3;', esperado='done'),
    'sugiere':   dict(demo='small', ajuste='',                              esperado='sugiere'),
    'sinbasico': dict(demo='base',  ajuste='S.essentials=0;',               esperado=None),
}


async def uno(b, R, W, H, tema, lang, caso):
    k = f'{W}_{tema}_{lang}_{caso}'
    C = CASOS[caso]
    ctx, pg, errs = await abrir(b, W, H, A.base_vacia(lang), tema, lang, reloj=G.RELOJ)
    try:
        await G.demo(pg, C['demo'], C['ajuste'])
        x = await G.datos(pg)
        cur = x['cur']
        F = FJ[C['demo']]
        # Los datos esperados salen de la tabla de 6bz.7; la app tiene que coincidir (si no, el caso no prueba lo que dice)
        e_t, f_t, m_t, D_t = F['e'], F['f'], F['m'], F['D']
        if caso == 'done':
            f_t = 3 * e_t
        if caso == 'sinbasico':
            e_t = 0
        mot = motivo(e_t, f_t, m_t, D_t, cur)
        Dh, _ = await G.leer_hoy(pg, lang, cur)
        ok(R, f'control_{k}_datos', abs(x['e'] - e_t) < 0.01 and abs(x['f'] - f_t) < 0.01 and abs(x['m'] - m_t) < 0.01
           and (caso == 'sinbasico' or Dh is None or Dh + x['mr'] == D_t), {'app': x, 'tabla': [e_t, f_t, m_t, D_t], 'hoy': Dh})
        ok(R, f'control_{k}_regla', mot == C['esperado'], {'regla': mot, 'esperado': C['esperado']})
        ab = await G.abrir_ahorrar(pg, lang)
        ok(R, f'control_{k}_hoja_abre', ab)
        v = await pg.evaluate(MIRA_JS, X_de(lang, cur, m_t, A)) if ab else {}
        T = TX[lang]
        w = v.get('why')
        otros = {n: v.get(n, 0) for n in ('ok', 'no', 'done')}
        if caso == 'ok':
            esp = T['cah_ok'].replace('{amt}', A.din(60000, cur))   # ₡60,000 (6bk.3: «cah_ok con ₡60,000»), no sale de la app
            ok(R, f'{k}_texto', bool(w) and norm(w['txt']) == norm(esp), {'esperado': esp, 'visto': w and w['txt']})
            ok(R, f'{k}_sin_boton', bool(w) and w['nbtn'] == 0 and not v.get('hay_cahSug') and not v.get('btnSug') and not v.get('sug'),
               {'botones_en_why': w and w['nbtn'], 'cahSug': v.get('hay_cahSug'), 'botones_sug': v.get('btnSug'), 'sugerencias': v.get('sug')})
            ok(R, f'{k}_mismo_numero_fila1', A.din(60000, cur) in norm(v.get('fila1', '')), {'fila1': v.get('fila1')})
            l1, l2 = v.get('l1'), v.get('l2')
            ok(R, f'{k}_entre_filas', bool(w and l1 and l2) and w['r']['t'] >= l1['b'] - 1 and w['r']['b'] <= l2['t'] + 1,
               {'fila1': l1, 'why': w and w['r'], 'fila2': l2})
            ok(R, f'{k}_solo_este', otros['no'] == 0 and otros['done'] == 0, otros)
        elif caso == 'no':
            B = w and w['b']
            ok(R, f'{k}_boton', bool(B) and w['nbtn'] == 1 and norm(B['txt'].replace(T['cah_no_go'], '').replace('›', '')) == norm(T['cah_no'])
               and w['sm'] is not None and norm(w['sm']['txt']) == norm(T['cah_no_go']), {'why': w})
            ok(R, f'{k}_go_debajo_y_flecha', bool(B and w['sm'] and w['ch']) and w['sm']['r']['t'] >= B['r']['t'] + 1
               and w['ch']['l'] >= w['sm']['r']['r'] - 0.5, {'sm': w and w['sm'], 'ch': w and w['ch']})
            c = v.get('cont')
            ok(R, f'{k}_borde_a_borde', bool(B and c) and abs(B['r']['l'] - c['l']) <= 1 and abs(B['r']['r'] - c['r']) <= 1, {'boton': B and B['r'], 'cont': c})
            ok(R, f'{k}_suave', bool(B) and B['bg'] == v.get('atrasBg'), {'boton': B and B['bg'], 'atras': v.get('atrasBg')})
            ok(R, f'{k}_sin_sugerencia', not v.get('hay_cahSug') and not v.get('btnSug') and not v.get('sug') and otros['ok'] == 0 and otros['done'] == 0,
               {'sug': v.get('sug'), 'btn': v.get('btnSug'), 'otros': otros})
            if B:
                await A.tocar(pg, '#cahWhy button')
                await esperar(pg, 700)
                d = await pg.evaluate(DESPUES_JS)
                q = await queda_a_la_vista(pg, lang)
                ok(R, f'{k}_va_a_tu_plata', not d['hoja'] and d['tab'] == 'savings' and d['activaTab'] == 'savings'
                   and norm(T['tab']) in norm(d['activa']), {'despues': d})
                ok(R, f'{k}_lo_que_te_queda_a_la_vista', q.get('hay') and q.get('visible'), q)
            else:
                ok(R, f'{k}_va_a_tu_plata', False, 'no hay botón')
        elif caso == 'done':
            ok(R, f'{k}_texto', bool(w) and norm(w['txt']) == norm(T['cah_done']), {'esperado': T['cah_done'], 'visto': w and w['txt']})
            ok(R, f'{k}_sin_boton', bool(w) and w['nbtn'] == 0 and not v.get('hay_cahSug') and not v.get('btnSug') and not v.get('sug'),
               {'botones_en_why': w and w['nbtn'], 'sug': v.get('sug')})
            ok(R, f'{k}_solo_este', otros['ok'] == 0 and otros['no'] == 0, otros)
        elif caso == 'sugiere':
            esp = T['cah_sug1'].replace('{amt}', A.din(51000, cur))
            ok(R, f'{k}_sugerencia', v.get('sugTxt', 0) >= 1 and any(esp in norm(s) for s in v.get('sug', [])) and v.get('hay_cahSug'),
               {'esperado': esp, 'vistas': v.get('sug'), 'cahSug': v.get('hay_cahSug')})
            ok(R, f'{k}_sin_motivo', w is None and otros == {'ok': 0, 'no': 0, 'done': 0}, {'why': w, 'otros': otros})
        else:  # sinbasico
            ok(R, f'{k}_sin_motivo', w is None and otros == {'ok': 0, 'no': 0, 'done': 0} and not v.get('hay_cahSug'),
               {'why': w, 'otros': otros})
        if caso in ('ok', 'no', 'done') and ab:
            # hay que volver a medir si el toque cerró la hoja (caso no)
            if caso != 'no':
                ok(R, f'{k}_cabe', bool(w) and not w['fuera'] and not w['anchoDesb'] and w['noscroll'] and v['desb'] == 0
                   and w['r']['l'] >= v['sheet']['l'] - 0.5 and w['r']['r'] <= v['sheet']['r'] + 0.5,
                   {'fuera': w and w['fuera'], 'anchoDesb': w and w['anchoDesb'], 'desb': v.get('desb'), 'why': w and w['r'], 'hoja': v.get('sheet')})
            else:
                ok(R, f'{k}_cabe', bool(w) and not w['fuera'] and not w['anchoDesb'] and v['desb'] == 0
                   and w['r']['l'] >= v['sheet']['l'] - 0.5 and w['r']['r'] <= v['sheet']['r'] + 0.5,
                   {'fuera': w and w['fuera'], 'anchoDesb': w and w['anchoDesb'], 'desb': v.get('desb'), 'why': w and w['r'], 'hoja': v.get('sheet')})
    except Exception as ex:
        ok(R, f'{k}_sin_excepcion', False, (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300])
    finally:
        ok(R, f'{k}_sin_errores', not errs, errs[:3])
        R['errores'] += errs[:3]
        await ctx.close()


def hacer(caso):
    async def fn(b):
        R = {'errores': []}
        for W, H, tema, lang in combos(var='T_COMBOS', temas=TEMAS, tamanos=TAM):
            await uno(b, R, W, H, tema, lang, caso)
        return R
    return fn


if __name__ == '__main__':
    import asyncio
    asyncio.run(correr([(c, hacer(c)) for c in CASOS], 'v7112/t_ahorro_motivo'))
