"""t65-nombre · spec 6n.15 (NOMBRE, Wilmer 14 oct; T044): la tarjeta «¿Cómo te gustaría que te llame?» sale de Hoy.

Qué mide:
  - con los datos de ejemplo («Lo de siempre», sin nombre y sin haberlo preguntado), en español y en inglés, a 320 × 568, 360 × 640 (desde la v7.96, 6au), 390 × 844 y 440 × 956:
    Hoy no tiene #nameCard en el DOM (no basta esconderla con CSS), no se ve la pregunta (ob_name_q) en Hoy, y no queda ningún botón con
    data-action name-save o name-later;
  - lo mismo con un estado que nunca vio la bienvenida (S.name vacío y nameAsked falso);
  - la bienvenida, paso del nombre, sigue preguntando «¿Cómo te gustaría que te llame?» con su ayuda (ob_name_hint) (6n.15 c);
  - Ajustes › «Cómo te llamo» (sName) guarda el nombre y Hoy saluda «Hola, Ana» (6n.15 d);
  - a 320 × 568, con las áreas seguras del iPhone (como v764/q08), los datos de ejemplo: «Tu próximo pago», el monto y «Ya pagué» se ven enteros
    sin bajar (6n.15 f, 6m.1 c medido de nuevo).
    v7.96 · spec 6au (Wilmer, «B · Como está», 3 nov 20:23:26Z): a 320 de ancho la pila se queda con su dibujo y «Ya pagué» puede quedar en parte
    bajo las pestañas. A 320 × 568 se siguen pidiendo enteros «Tu próximo pago» y el monto, y que «Ya pagué» esté; que quepa entero solo se anota.
    La misma medida, con las mismas áreas seguras, se hace también a 360 × 640, y ahí se pide todo entero (de 360 en adelante sigue valiendo).
Control: los datos de ejemplo cargan (Hoy muestra «Tu próximo pago»), y el estado de prueba no tiene nombre ni nameAsked.
Con la v7.64 falla: Hoy muestra #nameCard con los datos de ejemplo.
Mutantes que tiene que agarrar: la tarjeta solo escondida con CSS (sigue en el DOM); la bienvenida sin la pregunta.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, cargar_ejemplo, abrir_ajustes, esperar, js, t  # noqa: E402

PREG = {'es': '¿Cómo te gustaría que te llame?', 'en': 'What would you like me to call you?'}
AREAS = ":root{padding-top:47px!important} nav.tabs{padding-bottom:calc(6px + 34px)!important}"
SIN_TARJETA_JS = r"""
const q=arg;return {en_dom:!!document.getElementById('nameCard'),pregunta_a_la_vista:busca(view(),q,'igual').length>0,
  botones:document.querySelectorAll('#view [data-action=name-save],#view [data-action=name-later]').length,
  h1:(document.querySelector('#view h1')||{}).textContent||null}"""
MIDE_JS = r"""
const [eb,pb,cur]=arg;const e=busca(view(),eb,'igual')[0];const b=[...view().querySelectorAll('button')].find(x=>vis(x)&&lo(x.textContent)===lo(pb));
const nav=document.querySelector('nav.tabs,.tabs');const lim=nav&&vis(nav)?nav.getBoundingClientRect().top:innerHeight;
const card=e?(tarjetaDe(e)||e.parentElement):null;let big=null;if(card)for(const x of card.querySelectorAll('*')){if(!vis(x)||x.children.length)continue;if(!n(x.textContent).includes(cur))continue;const fs=tamLetra(x);if(!big||fs>big.fs)big={x,fs}}
const ok=x=>{if(!x)return false;const r=x.getBoundingClientRect();return r.top>=47-0.5&&r.bottom<=lim+0.5};
return {scrollY,limite:lim,eb:e?R(e):null,monto:big?R(big.x):null,boton:b?R(b):null,ok:ok(e)&&ok(big&&big.x)&&ok(b),
  ok_eb:ok(e),ok_monto:ok(big&&big.x),ok_boton:ok(b)}"""


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        for W, H in ((320, 568), (360, 640), (390, 844), (440, 956)):   # 360 × 640: spec 6au
            k = f'{lang}_{W}'
            ctx, pg, errs = await nueva(W, H, est=EST(lang=lang, name='', nameAsked=False))
            await cargar_ejemplo(pg, 'base')
            await a_pestana(pg, 'today')
            st = await pg.evaluate("()=>({name:S.name,asked:!!S.nameAsked})")
            R[f'ok_control_{k}_ejemplo_sin_nombre'] = not st['name'] and not st['asked'] and \
                await pg.evaluate(js("return busca(view(),arg,'igual').length>0"), await t(pg, 'eb_next'))
            d = await pg.evaluate(js(SIN_TARJETA_JS), PREG[lang])
            R[f'info_{k}'] = d
            R[f'ok_{k}_ejemplo_sin_tarjeta_del_nombre'] = not d['en_dom'] and not d['pregunta_a_la_vista'] and d['botones'] == 0
            if W in (320, 360):
                await pg.add_style_tag(content=AREAS); await esperar(pg, 300)
                await pg.evaluate("()=>window.scrollTo(0,0)"); await esperar(pg, 200)
                m = await pg.evaluate(js(MIDE_JS), [await t(pg, 'eb_next'), await t(pg, 'paid_btn'), '₡'])
                R[f'info_{k}_sin_bajar'] = m
                if W == 320:   # v7.96 · spec 6au: a 320 de ancho «Ya pagué» puede quedar en parte bajo las pestañas; el pago y el monto, enteros
                    R[f'ok_{k}_pago_sin_bajar_y_ya_pague_esta'] = bool(m['ok_eb'] and m['ok_monto']) and m['boton'] is not None and m['scrollY'] == 0
                    R[f'info_{k}_ya_pague_entero'] = m['ok_boton']
                else:          # v7.96 · spec 6au: de 360 de ancho en adelante sigue valiendo 6m.1 c entero
                    R[f'ok_{k}_pago_y_ya_pague_sin_bajar'] = bool(m['ok']) and m['scrollY'] == 0
            R[f'errores_{k}'] = errs; await ctx.close()
        # un estado que nunca vio la bienvenida (sin nombre, nameAsked falso)
        ctx, pg, errs = await nueva(390, 844, est=EST(lang=lang, name='', nameAsked=False))
        await a_pestana(pg, 'today')
        d = await pg.evaluate(js(SIN_TARJETA_JS), PREG[lang])
        R[f'info_{lang}_nunca_preguntado'] = d
        R[f'ok_{lang}_nunca_preguntado_sin_tarjeta'] = not d['en_dom'] and not d['pregunta_a_la_vista'] and d['botones'] == 0
        R[f'errores_{lang}_nunca'] = errs; await ctx.close()
    # la bienvenida sigue preguntando el nombre
    ctx, pg, errs = await nueva(390, 844)
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 400)
    b = await pg.evaluate("()=>{const o=document.querySelector('.onb');return o?o.innerText.replace(/[\\u00a0\\u202f]/g,' '):''}")
    R['info_bienvenida'] = b[:300]
    R['ok_bienvenida_pregunta_el_nombre'] = PREG['es'] in b and await pg.evaluate("()=>!!document.getElementById('onbName')")
    R['ok_bienvenida_con_su_ayuda'] = (await t(pg, 'ob_name_hint')) in b
    R['errores_bienvenida'] = errs; await ctx.close()
    # Ajustes › «Cómo te llamo» guarda y Hoy saluda
    ctx, pg, errs = await nueva(390, 844, est=EST(name='', nameAsked=False))
    await abrir_ajustes(pg)
    await pg.evaluate("(()=>{if(document.documentElement.dataset.reac!=='numeros-a-la-vista')throw new Error('Ajustes sin «Tus números a la vista» (fila 45, 6v8.40)')})()"); await pg.click('#view .door[data-k=name]'); await esperar(pg, 500)
    R['ok_control_ajustes_hoja_del_nombre'] = await pg.evaluate("()=>!!document.getElementById('sName')")
    await pg.fill('#sName', 'Ana'); await pg.click('[data-action=set-save]'); await esperar(pg, 450)
    await pg.click('[data-action=set-close]'); await esperar(pg, 500)
    await a_pestana(pg, 'today')
    h1 = await pg.evaluate("()=>(document.querySelector('#view h1')||{}).textContent||null")
    R['info_saludo'] = h1
    R['ok_ajustes_guarda_y_hoy_saluda'] = h1 == 'Hola, Ana'
    R['errores_ajustes'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-nombre', caso)
