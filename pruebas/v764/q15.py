"""q15 · 6m.13 b y c (8f 9; Q15): en Ajustes, la fila «Moneda ₡ ›» justo encima de «Más», su hoja, el cambio de símbolo, y «Más» sin la moneda.

Qué mide (390 y 320 en español, 375 y 440×956 en inglés; a 390 también de noche):
  - en la pantalla de Ajustes hay una fila (botón ancho) que empieza con set_currency y trae el símbolo elegido (₡) a la derecha
    (el centro del símbolo queda en la mitad derecha de la fila);
  - es la fila que va justo antes de «Más» (set_more), en la misma lista, sin otra fila en medio y a 24 px o menos;
  - tiene el mismo aspecto que Idioma (set_lang) y Tema (set_theme): misma clase, mismo alto (±2 px), mismo fondo, misma letra del rótulo,
    y el valor de la derecha con el mismo color y tamaño que «Español»/«English» en Idioma; si Idioma lleva «›», Moneda también;
  - tocarla abre una hoja con las cinco monedas (₡, $, €, £, MX$) como botones de 44 px de ancho o más (y 44 de alto: toques de 44 × 44,
    «Siempre»), con currency_hint y con «Atrás» (ob_back), que la cierra sin preguntar y deja Ajustes a la vista;
  - tocar «$» se aplica en el acto: el estado guardado pasa a «$» sin tocar nada más, y al volver la fila dice «$»;
  - la hoja «Más» no trae la moneda: ni el rótulo set_currency, ni currency_hint, ni botones «₡»/«MX$»;
  - el subtítulo de «Más» es el nuevo set_more_sub («Ejemplos, archivos y recorrido» / «Samples, files and tour»): en el diccionario y en la fila.
Control: se encuentran las filas de Idioma, Tema y «Más», y la hoja «Más» abre (trae set_demo_h). Con la v7.63, que la moneda se detecte dentro
de «Más» (info_*_mas_trae_moneda: true) muestra que la medida de «Más sin la moneda» puede fallar.
Con la v7.63 falla: no hay fila «Moneda» (está dentro de «Más»), y set_more_sub dice «Moneda, ejemplos, archivos y recorrido».

Supuestos: Ajustes es la pantalla de #view que abre el botón de ajustes del encabezado (como en la v7.63); una «fila» es un botón de 60 % del
ancho o más; el valor de la derecha es el elemento más hondo cuyo texto es el símbolo; el título de la hoja de la moneda no lo fija el spec
(se informa); «Atrás» es ob_back, como en las demás hojas de Ajustes.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, TX, abierta, confirmacion_abierta, abrir_ajustes, cerrar_hoja, esperar, estado_app, js, solo_este, t, texto_hoja, titulo_hoja, tocar_marcado  # noqa: E402

MONEDAS = ['₡', '$', '€', '£', 'MX$']

FILAS_JS = r"""
const [labs,vals]=arg;const V=view();const filas=[...V.querySelectorAll('button,[role=button],a[href]')].filter(b=>vis(b)&&b.getBoundingClientRect().width>=0.6*innerWidth&&!fueraDeVista(b))
  .sort((a,b)=>a.getBoundingClientRect().top-b.getBoundingClientRect().top);
const hondo=(r,txt)=>{const L=busca(r,txt,'igual');return L[0]||null};
const una=(b,i)=>{const q=getComputedStyle(b);const out={i,texto:n(b.textContent),rect:R(b),clase:b.className,alto:Math.round(b.getBoundingClientRect().height*10)/10,fondo:q.backgroundColor,padre:b.parentElement===filas[0].parentElement};
  const l=b.firstElementChild?[...b.querySelectorAll('*')].find(e=>vis(e)&&e.children.length===0&&n(e.textContent))||b:b;out.letra_rotulo=[getComputedStyle(l).fontSize,getComputedStyle(l).fontWeight];
  out.chev=lo(b.textContent).includes('›')||!!b.querySelector('.chev');return out};
const res={};const idx={};
filas.forEach((b,i)=>{const s=lo(b.textContent);for(const k in labs){if(idx[k]===undefined&&s.startsWith(lo(labs[k])))idx[k]=i}});
for(const k in idx){const b=filas[idx[k]];res[k]=una(b,idx[k]);res[k].mismo_padre_que_mas=idx.mas!==undefined&&b.parentElement===filas[idx.mas].parentElement;
  const v=vals[k]?hondo(b,vals[k]):null;if(v){const q=getComputedStyle(v),rb=b.getBoundingClientRect(),rv=v.getBoundingClientRect();res[k].valor={texto:n(v.textContent),color:q.color,letra:q.fontSize,a_la_derecha:(rv.left+rv.right)/2>(rb.left+rb.right)/2}}}
if(idx.moneda!==undefined)filas[idx.moneda].setAttribute('data-q15','moneda');if(idx.mas!==undefined)filas[idx.mas].setAttribute('data-q15','mas');
return {n:filas.length,res}"""

MONEDAS_JS = r"""
const [mon]=arg;const S_=document.getElementById('sheet');const out={};
for(const c of mon){const L=busca(S_,c,'igual').map(e=>botonDe(e)||e).filter(vis);const b=L[0];if(!b){out[c]=null;continue}
  const r=b.getBoundingClientRect();out[c]={ancho:Math.round(r.width*10)/10,alto:Math.round(r.height*10)/10,es_boton:!!botonDe(b),pressed:b.getAttribute('aria-pressed')}}
return out"""


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'en', 'light'), (440, 956, 'en', 'light')):
        k = f'{W}_{lang}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema, cur='₡'))
        await abrir_ajustes(pg)
        labs = {'idioma': await t(pg, 'set_lang'), 'tema': await t(pg, 'set_theme'), 'mas': await t(pg, 'set_more'), 'moneda': await t(pg, 'set_currency')}
        vals = {'idioma': 'English' if lang == 'en' else 'Español', 'moneda': '₡'}
        d = await pg.evaluate(js(FILAS_JS), [labs, vals])
        f = d['res']
        R[f'info_{k}_filas'] = d
        for nm in ('idioma', 'tema', 'mas'):
            R[f'ok_control_{k}_fila_{nm}'] = nm in f
        mo, ma, idi, te = f.get('moneda'), f.get('mas'), f.get('idioma'), f.get('tema')
        R[f'ok_{k}_hay_fila_moneda'] = mo is not None
        R[f'ok_{k}_moneda_trae_el_simbolo_a_la_derecha'] = bool(mo and mo.get('valor') and mo['valor']['a_la_derecha'])
        R[f'ok_{k}_moneda_justo_encima_de_mas'] = bool(mo and ma) and mo['i'] == ma['i'] - 1 and mo['mismo_padre_que_mas'] and 0 <= ma['rect'][1] - mo['rect'][3] <= 24
        mismo = bool(mo and idi and te)
        if mismo:
            for o in (idi, te):
                mismo = mismo and mo['clase'] == o['clase'] and abs(mo['alto'] - o['alto']) <= 2 and mo['fondo'] == o['fondo'] and mo['letra_rotulo'] == o['letra_rotulo']
            mismo = mismo and (not idi['chev'] or mo['chev'])
            iv, mv = idi.get('valor'), mo.get('valor')
            mismo = mismo and bool(iv and mv) and iv['color'] == mv['color'] and iv['letra'] == mv['letra']
        R[f'ok_{k}_moneda_como_idioma_y_tema'] = mismo
        # set_more_sub
        sub_dic = await t(pg, 'set_more_sub')
        R[f'info_{k}_set_more_sub'] = sub_dic
        R[f'ok_{k}_set_more_sub_nuevo_en_el_diccionario'] = sub_dic == TX[lang]['set_more_sub']
        R[f'ok_{k}_set_more_sub_nuevo_en_la_fila'] = bool(ma) and TX[lang]['set_more_sub'] in ma['texto'] and labs['moneda'] not in ma['texto']
        # la hoja de la moneda
        if mo and await tocar_marcado(pg, "return document.querySelector('[data-q15=moneda]')"):
            R[f'info_{k}_hoja_moneda_titulo'] = await titulo_hoja(pg)
            txt = await texto_hoja(pg)
            m = await pg.evaluate(js(MONEDAS_JS), [MONEDAS])
            R[f'info_{k}_monedas'] = m
            R[f'ok_{k}_hoja_abre'] = await abierta(pg)
            R[f'ok_{k}_hoja_cinco_monedas'] = all(m.get(c) and m[c]['es_boton'] for c in MONEDAS)
            R[f'ok_{k}_monedas_44_de_ancho'] = all(m.get(c) and m[c]['ancho'] >= 44 for c in MONEDAS)
            R[f'ok_{k}_monedas_44_de_alto'] = all(m.get(c) and m[c]['alto'] >= 44 for c in MONEDAS)
            R[f'ok_{k}_hoja_con_currency_hint'] = (await t(pg, 'currency_hint')) in txt
            atras = await t(pg, 'ob_back')
            R[f'ok_{k}_hoja_con_atras'] = await pg.evaluate(js("return busca(document.getElementById('sheet'),arg,'igual').some(e=>vis(botonDe(e)||e))"), atras)
            # «$» se aplica al tocarlo
            await tocar_marcado(pg, "const L=busca(document.getElementById('sheet'),'$','igual').map(e=>botonDe(e)||e).filter(vis);return L[0]||null", espera=500)
            st = await estado_app(pg)
            R[f'ok_{k}_dolar_se_aplica_al_tocarlo'] = bool(st) and st.get('cur') == '$'
            R[f'info_{k}_cur_despues'] = st and st.get('cur')
            m2 = await pg.evaluate(js(MONEDAS_JS), [MONEDAS]) if await abierta(pg) else {}
            R[f'info_{k}_dolar_pressed'] = (m2.get('$') or {}).get('pressed')
            # «Atrás» cierra sin preguntar
            if await abierta(pg):
                await tocar_marcado(pg, "const L=busca(document.getElementById('sheet'),arg,'igual').map(e=>botonDe(e)||e).filter(vis);return L[L.length-1]||null", atras, espera=650)
            conf = await confirmacion_abierta(pg)
            R[f'ok_{k}_atras_cierra_sin_preguntar'] = not await abierta(pg) and not conf
            R[f'info_{k}_tras_atras'] = {'hoja_abierta': await abierta(pg), 'pregunta': conf, 'titulo': await titulo_hoja(pg)}
            d2 = await pg.evaluate(js(FILAS_JS), [labs, {'moneda': '$', 'idioma': vals['idioma']}])
            mo2 = d2['res'].get('moneda')
            R[f'ok_{k}_la_fila_dice_dolar'] = bool(mo2 and mo2.get('valor') and mo2['valor']['texto'] == '$')
        else:
            R[f'ok_{k}_hoja_abre'] = False
        await cerrar_hoja(pg)
        # «Más» sin la moneda
        await abrir_ajustes(pg)
        await pg.evaluate(js(FILAS_JS), [labs, vals])
        if await tocar_marcado(pg, "return document.querySelector('[data-q15=mas]')"):
            txt = await texto_hoja(pg)
            R[f'ok_control_{k}_mas_abre'] = await abierta(pg) and (await t(pg, 'set_demo_h')) in txt
            hay = await pg.evaluate(js("const S_=document.getElementById('sheet');return {rotulo:busca(S_,arg[0],'igual').length,pista:busca(S_,arg[1],'igual').length,colon:busca(S_,'₡','igual').filter(e=>botonDe(e)).length,mx:busca(S_,'MX$','igual').length}"),
                                    [labs['moneda'], await t(pg, 'currency_hint')])
            R[f'info_{k}_mas_trae_moneda'] = hay
            R[f'ok_{k}_mas_sin_la_moneda'] = not any(hay.values())
        else:
            R[f'ok_control_{k}_mas_abre'] = False
        await cerrar_hoja(pg)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q15', caso)
