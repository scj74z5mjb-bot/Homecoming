"""v7111/q_ahorro.py · spec 6bj.4 (Wilmer eligió Q, 7 nov 04:17:14Z): en la hoja «¿Querés ahorrar? Acá te ayudo» la sugerencia es el botón,
y «Atrás» va abajo junto a «Agregué».

Regla 12: la escribe un agente que no hizo el cambio, desde el texto de 6bj.4 (y de 6bz.7, que cita), sin leer el código nuevo. De la app se
usa lo que ya usaban v6bz/ahorrar.py y v6bz/sugerir.py para LLEGAR (loadDemo, la fila cah_h de Progreso, tocar afuera) y para LEER
(#sheet, #sheetBody y su h3, #sFund); lo nuevo se busca por su TEXTO: 6bj.4 no le pone nombre. Los textos se copian del spec: cah_sug0/1
de 6bz.7 sin el punto final (6bj.4 «Texto»), cah_llw…cah_ll3 de 6bz.7, ob_back («Atrás» / «Back») y sav_add («Agregué» / «I added»), que
ya existen. Las cifras (6bz.7, «no cambian») salen de la tabla de 6bz.7 y de la referencia independiente v6bz/sug7_ref.py.

Casos, a 320 × 568, 390 × 844 y 440 × 956, de día y de noche, en español y en inglés (12 combinaciones; Q_COMBOS=320_dark_en elige):
  sugiere   «Muchas deudas pequeñas» (loadDemo('small'), reloj 6 nov 2026): la tabla de 6bz.7 dice «Te sugiero subir a ₡51,000 al mes» y
            «Así llegás a una semana de lo básico en ene. 2027»
    · ok_*_un_boton          la sugerencia (el renglón cah_sug1 y el de la fecha) está dentro de UN solo botón (button / role=button), que
                             también tiene «›»; ningún otro botón tiene el renglón
    · ok_*_sin_punto         el renglón es cah_sug1 sin punto final, exacto; no se ve con punto
    · ok_*_fecha_debajo      la fecha (cah_llw con «ene. 2027» / «Jan 2027») va debajo del renglón, dentro del botón
    · ok_*_flecha_derecha    «›» va a la derecha de los dos renglones
    · ok_*_borde_a_borde     el botón va de borde a borde del contenido de la hoja (el ancho de #sheetBody sin su relleno, ±1 px)
    · ok_*_suave             el botón es suave: su fondo es el mismo que el de «Atrás», que 6bj.4 llama suave
    · ok_*_sin_cifra_repetida  ningún otro botón de la hoja trae la cifra (₡51,000), y no hay botón «Apartar ₡X» (wz3_use_max)
    · ok_*_debajo_fila1      el botón va debajo de la fila «1. Apartalo el día de pago» y arriba de «2. Guardalo aparte»
    · ok_*_abre              tocarlo abre «Ahorro al mes» (f_fundm) con #sFund a la vista y ₡51,000 escrito
    · ok_*_pie               «Atrás» y «Agregué», los dos debajo de la fila 5, en la misma fila (±1 px), del mismo ancho (±1 px), «Atrás» a
                             la izquierda; cada uno en un renglón (su texto en una sola línea) y sin salirse de la hoja
    · ok_*_atras_cierra      tocar «Atrás» cierra la hoja (ninguna hoja abierta después)
  nada      el mismo ejemplo con tres meses de lo básico ahorrados (S.fund.balance = 3 × lo básico): la referencia no sugiere nada
    · ok_*_sin_caja          ningún renglón de sugerencia (con o sin punto), ninguna fecha, ningún botón con «Te sugiero»; el pie sigue
                             (ok_*_pie, ok_*_atras_cierra)
  · ok_control_*             la hoja abre (título cah_h), los datos son los de la tabla, la referencia da lo de la tabla
  · ok_*_sin_errores         ni errores de consola ni pageerror
Solo se anota (info_*): el color del renglón («en azul») y de la fecha («chico y gris»), sus tamaños de letra.
Falla con f5808fe1 (renglón con punto, botón aparte «Apartar ₡51,000», sin «Atrás» abajo) y pasa con la punta de proto/v7111 (d4027621).

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7111/q_ahorro.py [carpeta-de-la-app]      (sin nada: ../app)     SOLO=sugiere|nada · Q_COMBOS=440_light_es
Un JSON por caso; termina con assert. Solo Chromium; no comprobado en iPhone.
"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v6bz'))
import sugerir as G  # noqa: E402  (la prueba de 6bz.7: demo(), abrir_ahorrar(), datos(), leer_hoy(), la tabla FIJOS y la referencia)
import ahorrar as A  # noqa: E402
from _v7100 import abrir, norm, ok, correr, combos  # noqa: E402
from _comun import esperar  # noqa: E402

TAM = [(320, 568), (390, 844), (440, 956)]
TEMAS = ['light', 'dark']
F = G.FIJOS['small']   # e 480,000 · f 40,000 · m 10,000 · D 103,333 · S 51,000 · cah_sug1 · cah_llw · ene. 2027

# 6bz.7 con el cambio de 6bj.4 («cah_sug0 y cah_sug1 pierden el punto final»). Las fechas, igual que en 6bz.7.
TX = {
    'es': {'cah_sug0': 'Te sugiero apartar {amt} al mes', 'cah_sug1': 'Te sugiero subir a {amt} al mes',
           'cah_llw': 'Así llegás a una semana de lo básico en {month}.', 'cah_ll1': 'Así llegás a un mes de lo básico en {month}.',
           'cah_ll2': 'Así llegás a dos meses de lo básico en {month}.', 'cah_ll3': 'Así llegás a tres meses de lo básico en {month}.',
           'ob_back': 'Atrás', 'sav_add': 'Agregué', 'wz3_use_max': 'Apartar {max}', 'sug_raiz': 'Te sugiero'},
    'en': {'cah_sug0': 'I suggest setting aside {amt} a month', 'cah_sug1': 'I suggest going up to {amt} a month',
           'cah_llw': 'That way you reach one week of your essentials by {month}.', 'cah_ll1': 'That way you reach one month of your essentials by {month}.',
           'cah_ll2': 'That way you reach two months of your essentials by {month}.', 'cah_ll3': 'That way you reach three months of your essentials by {month}.',
           'ob_back': 'Back', 'sav_add': 'I added', 'wz3_use_max': 'Set aside {max}', 'sug_raiz': 'I suggest'},
}
FECHAS = ['cah_llw', 'cah_ll1', 'cah_ll2', 'cah_ll3']

MIRA_JS = "(X)=>{" + A.N_JS + r"""
  const sb=document.getElementById('sheetBody'),sh=document.getElementById('sheet');if(!sb||!sh)return {abierta:false};
  const h=sb.querySelector('h3,h2');const all=[...sb.querySelectorAll('*')].filter(vis);
  const hondo=pred=>all.filter(e=>pred(N(e.textContent))&&![...e.children].some(c=>pred(N(c.textContent))));
  const clic='button,[role=button]';
  const btns=[...sb.querySelectorAll(clic)].filter(e=>vis(e)&&!e.parentElement.closest(clic));
  // un texto se busca como elemento (el más hondo que lo tiene entero) o como nodo de texto suelto (dentro de un botón con otros hijos)
  const buscar=pred=>{const out=hondo(pred).map(e=>({el:e,r:R(e)}));const w=document.createTreeWalker(sb,NodeFilter.SHOW_TEXT);let n;
    while((n=w.nextNode())){const p=n.parentElement;if(!p||!vis(p)||!pred(N(n.data))||out.some(o=>o.el===p))continue;
      const rg=document.createRange();rg.selectNodeContents(n);const r=rg.getBoundingClientRect();if(r.width<1)continue;
      out.push({el:p,r:{l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height}})}return out};
  const linX=buscar(t=>t===N(X.linea)),linP=buscar(t=>t===N(X.linea)+'.');
  const fecX=X.fecha?buscar(t=>t===N(X.fecha)):[];const lin=linX.map(o=>o.el),fec=fecX.map(o=>o.el);
  const reF=new RegExp('^('+X.reF.join('|')+')$');const fechas=buscar(t=>reF.test(t)).map(o=>o.el);
  const reS=new RegExp(X.reS);const sug=hondo(t=>reS.test(t));
  const B=lin[0]?lin[0].closest(clic):null;
  const conLinea=btns.filter(b=>N(b.textContent).includes(N(X.linea)));
  let flecha=null;if(B){const f=[...B.querySelectorAll('*')].filter(e=>vis(e)&&N(e.textContent)==='›');flecha=f.length?R(f[f.length-1]):null;}
  const cs=getComputedStyle(sb),cl=sb.getBoundingClientRect();const cont={l:cl.left+parseFloat(cs.paddingLeft)+parseFloat(cs.borderLeftWidth),
    r:cl.right-parseFloat(cs.paddingRight)-parseFloat(cs.borderRightWidth)};
  const reA=new RegExp('^'+X.reA+'$');
  const conCifra=btns.filter(b=>b!==B&&N(b.textContent).includes(X.cifra)).map(b=>N(b.textContent).slice(0,80));
  const apartar=btns.filter(b=>reA.test(N(b.textContent))).map(b=>N(b.textContent));
  const exacto=t=>btns.filter(b=>N(b.textContent)===N(t));
  const lineas=e=>{const rg=document.createRange();rg.selectNodeContents(e);const tops=[...rg.getClientRects()].filter(r=>r.width>0.5).map(r=>Math.round(r.top));
    return new Set(tops).size};
  const atras=exacto(X.back),agre=exacto(X.add);
  const lab=t=>{const c=hondo(x=>x.includes(N(t)));return c[0]?R(c[0]):null};
  const color=e=>e?getComputedStyle(e).color:null,letra=e=>e?parseFloat(getComputedStyle(e).fontSize):null;
  if(B)B.setAttribute('data-q6bj4','sug');if(atras[0])atras[0].setAttribute('data-q6bj4','atras');
  return {abierta:sh.classList.contains('open'),titulo:h?N(h.textContent):'',W:innerWidth,
    lin:linX.map(o=>o.r),linP:linP.length,fec:fecX.map(o=>o.r),fechas:fechas.map(e=>N(e.textContent).slice(0,90)),sug:sug.map(e=>N(e.textContent).slice(0,90)),
    B:B?{r:R(B),txt:N(B.textContent).slice(0,140),fecha_dentro:!!(fec[0]&&B.contains(fec[0])),bg:getComputedStyle(B).backgroundColor}:null,
    n_con_linea:conLinea.length,flecha,cont,conCifra,apartar,
    atras:atras.map(e=>({r:R(e),lineas:lineas(e),bg:getComputedStyle(e).backgroundColor})),agre:agre.map(e=>({r:R(e),lineas:lineas(e)})),
    l1:lab(X.l1),l2:lab(X.l2),l5:lab(X.l5),
    estilo:{linea:{color:color(lin[0]),px:letra(lin[0])},fecha:{color:color(fec[0]),px:letra(fec[0])}}}}"""

CAMPO_JS = G.CAMPO_JS


def X_de(lang, cur, sugiere=True):
    T, T0 = TX[lang], A.TX[lang]
    linea = T['cah_sug1'].replace('{amt}', A.din(F['S'], cur))
    fecha = T['cah_llw'].replace('{month}', G.mes_corto(lang, F['ve'][2]))
    return {'linea': linea if sugiere else '\u0000', 'fecha': fecha if sugiere else None,
            'reF': [G.patron(T[k]) for k in FECHAS], 'reS': '^' + G._js_esc(norm(T['sug_raiz'])),
            'reA': G.patron(T['wz3_use_max']), 'cifra': A.din(F['S'], cur),
            'back': T['ob_back'], 'add': T['sav_add'], 'l1': T0['cah_1'], 'l2': T0['cah_2'], 'l5': T0['cah_5']}


def cerca(a, b, tol=1.0):
    return a is not None and b is not None and abs(a - b) <= tol


def pie(R, k, v):
    a, g = v.get('atras', []), v.get('agre', [])
    info = {'atras': a, 'agregue': g, 'fila5': v.get('l5'), 'W': v.get('W')}
    if len(a) != 1 or len(g) != 1 or not v.get('l5'):
        ok(R, f'{k}_pie', False, info); return
    ra, rg = a[0]['r'], g[0]['r']
    bien = (ra['t'] >= v['l5']['b'] - 1 and rg['t'] >= v['l5']['b'] - 1 and cerca(ra['t'], rg['t']) and cerca(ra['b'], rg['b'])
            and cerca(ra['w'], rg['w']) and ra['r'] <= rg['l'] + 0.5 and a[0]['lineas'] == 1 and g[0]['lineas'] == 1
            and ra['l'] >= -0.5 and rg['r'] <= v['W'] + 0.5)
    ok(R, f'{k}_pie', bien, info)


async def atras_cierra(pg, R, k):
    hay = await pg.evaluate("()=>!!document.querySelector('#sheetBody [data-q6bj4=atras]')")
    if hay:
        await A.tocar(pg, '#sheetBody [data-q6bj4=atras]')
    abierta = await A.hoja_abierta(pg)
    ok(R, f'{k}_atras_cierra', hay and not abierta, {'hay_atras': hay, 'hoja_abierta': abierta})


async def uno(b, R, W, H, tema, lang, caso):
    k = f'{W}_{tema}_{lang}_{caso}'
    ctx, pg, errs = await abrir(b, W, H, A.base_vacia(lang), tema, lang, reloj=G.RELOJ)
    try:
        await G.demo(pg, 'small', '' if caso == 'sugiere' else 'S.fund.balance=S.essentials*3;')
        x = await G.datos(pg)
        cur = x['cur']
        Dh, hx = await G.leer_hoy(pg, lang, cur)
        D = None if Dh is None else Dh + x['mr']
        r = G.sugerencia(x['e'], x['f'], x['mr'], D if D is not None else F['D'], cur, G.HOY, ess=x['er'], m_raw=x['m'])
        R[f'info_{k}_ref'] = r
        if caso == 'sugiere':
            ok(R, f'control_{k}_datos', (x['e'], x['f'], x['m']) == (F['e'], F['f'], F['m']) and D == F['D'], {'datos': x, 'D': D})
            ok(R, f'control_{k}_ref', r.get('caso') == 'sugiere' and r.get('S') == F['S'] and r.get('linea') == 'cah_sug1'
               and r.get('escalon') == 'cah_llw' and r.get('fecha') == F['ve'][2], r)
        else:
            ok(R, f'control_{k}_datos', x['f'] >= 3 * x['e'] > 0, x)
            ok(R, f'control_{k}_ref', r.get('caso') != 'sugiere', r)
        ab = await G.abrir_ahorrar(pg, lang)
        ok(R, f'control_{k}_hoja_abre', ab)
        X = X_de(lang, cur, caso == 'sugiere')
        v = await pg.evaluate(MIRA_JS, X) if ab else {}
        R[f'info_{k}_estilo'] = v.get('estilo')
        if caso == 'sugiere':
            B = v.get('B')
            ok(R, f'{k}_un_boton', bool(B) and v.get('n_con_linea') == 1 and B['fecha_dentro'] and v.get('flecha') is not None,
               {'boton': B, 'botones_con_el_renglon': v.get('n_con_linea'), 'flecha': v.get('flecha'), 'sugerencias_vistas': v.get('sug')})
            ok(R, f'{k}_sin_punto', len(v.get('lin', [])) == 1 and v.get('linP') == 0,
               {'sin_punto': len(v.get('lin', [])), 'con_punto': v.get('linP'), 'esperado': X['linea'], 'vistas': v.get('sug')})
            L, Fe = (v.get('lin') or [None])[0], (v.get('fec') or [None])[0]
            ok(R, f'{k}_fecha_debajo', bool(L and Fe) and Fe['t'] >= L['b'] - 1 and bool(B and B['fecha_dentro']),
               {'renglon': L, 'fecha': Fe, 'esperada': X['fecha'], 'fechas_vistas': v.get('fechas')})
            fl = v.get('flecha')
            ok(R, f'{k}_flecha_derecha', bool(fl and L and Fe) and fl['l'] >= max(L['r'], Fe['r']) - 0.5, {'flecha': fl, 'renglon': L, 'fecha': Fe})
            c = v.get('cont')
            ok(R, f'{k}_borde_a_borde', bool(B and c) and cerca(B['r']['l'], c['l']) and cerca(B['r']['r'], c['r']), {'boton': B and B['r'], 'contenido': c})
            at = v.get('atras') or []
            ok(R, f'{k}_suave', bool(B and at) and B['bg'] == at[0]['bg'], {'boton': B and B['bg'], 'atras': at and at[0]['bg']})
            ok(R, f'{k}_sin_cifra_repetida', bool(B) and not v.get('conCifra') and not v.get('apartar'),
               {'otros_con_la_cifra': v.get('conCifra'), 'apartar': v.get('apartar')})
            ok(R, f'{k}_debajo_fila1', bool(B and v.get('l1') and v.get('l2')) and B['r']['t'] >= v['l1']['b'] - 1 and B['r']['b'] <= v['l2']['t'] + 1,
               {'fila1': v.get('l1'), 'boton': B and B['r'], 'fila2': v.get('l2')})
            pie(R, k, v)
            if B:
                await A.tocar(pg, '#sheetBody [data-q6bj4=sug]')
                cm = await pg.evaluate(CAMPO_JS)
                ok(R, f'{k}_abre', cm['abierta'] and norm(cm['titulo']) == norm(A.TX[lang]['f_fundm']) and cm['en_hoja'] and cm['visible']
                   and A.cifra(cm['valor']) == F['S'], cm)
                await A.cerrar_todo(pg)
                ab2 = await G.abrir_ahorrar(pg, lang)
                v = await pg.evaluate(MIRA_JS, X) if ab2 else {}
            else:
                ok(R, f'{k}_abre', False, 'no hay botón')
            await atras_cierra(pg, R, k)
        else:
            ok(R, f'{k}_sin_caja', ab and not v.get('sug') and not v.get('fechas') and not v.get('apartar'),
               {'sugerencias': v.get('sug'), 'fechas': v.get('fechas'), 'apartar': v.get('apartar')})
            pie(R, k, v)
            await atras_cierra(pg, R, k)
    except Exception as ex:
        ok(R, f'{k}_sin_excepcion', False, (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:300])
    finally:
        ok(R, f'{k}_sin_errores', not errs, errs[:3])
        R['errores'] += errs[:3]
        await ctx.close()


def hacer(caso):
    async def fn(b):
        R = {'errores': []}
        for W, H, tema, lang in combos(var='Q_COMBOS', temas=TEMAS, tamanos=TAM):
            await uno(b, R, W, H, tema, lang, caso)
        return R
    return fn


if __name__ == '__main__':
    import asyncio
    asyncio.run(correr([('sugiere', hacer('sugiere')), ('nada', hacer('nada'))], 'v7111/q_ahorro'))
