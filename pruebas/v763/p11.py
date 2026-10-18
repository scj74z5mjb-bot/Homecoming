"""p11 · P11 (LENGUAJE 8; L32 3a; spec propuesto 6m.7): los rótulos de las cajitas van con mayúscula solo en la primera letra; «TU PRÓXIMO PAGO»
y los rótulos de las tarjetas siguen en mayúscula. Es CSS: el diccionario no cambia.

Qué mide, a 390×844, de día, en español y en inglés, el texto como se VE (innerText, que ya trae el text-transform):
  - rótulos de cajitas: (a) los de eb_hours («Tu deuda, en horas de trabajo») y eb_until («Hasta tu día de pago») en Hoy, y (b) el rótulo de
    cada cajita que se encuentre (buscada por su forma, como en p16) en Hoy, Tu plata, Progreso y las hojas de una deuda, entradas y salidas,
    ¿Y si…?, el camino y el gasto del año. Se ven tal como están en el diccionario (primera letra en mayúscula, lo demás no);
  - rótulos de tarjetas, en mayúscula: eb_next («TU PRÓXIMO PAGO») en Hoy; eb_total, plan_h y plan_split_h en Deudas; mn_left_eb, mn_month,
    eb_fund, st_year_t y agui_t en Tu plata; dv_eb y history en la hoja de una deuda;
  - el diccionario no cambió: eb_hours, eb_until y eb_next siguen escritos como en la v7.62 (en el diccionario, «Tu próximo pago»).
Control: cada rótulo de la lista se encuentra en su pantalla (si no, falla por eso y no por la letra).

Supuestos (el plan no los fija):
  - LENGUAJE 8 nombra como cajitas «Tu deuda, en horas de trabajo» y «Hasta que te paguen» (hoy «Hasta tu día de pago», D3). En la v7.62 son
    rótulos de tarjetas de Hoy y P18 (v7.64) los pasa a cajitas. Corregido el 17 oct (revisión independiente, al pegar 6m con el sí de Wilmer):
    mientras estén en la tarjeta (#hoursCard, #untilCard) van en mayúscula, como dice 6m.7 para las tarjetas; en una cajita, en minúscula
    (claves ok_*_horas_* y ok_*_hasta_*). Con eso p11 ya se cumplía con la v7.62, como p14: en la v7.63 no hay cajitas todavía.
  - «Rótulo de una tarjeta» = el elemento con ese texto exacto (sin contar mayúsculas) que no está dentro de un botón ni de un enlace y que es el
    primer texto de su caja; si ninguno es el primero (plan_split_h y history, que son rótulos de una sección dentro de la tarjeta o la hoja), los
    que no están en un botón. Así no se confunde con una fila que dice lo mismo («Lo que te queda» y «Gastos del año» en «Tu mes») ni con el
    título de la tarjeta del aguinaldo, que repite «Tu aguinaldo» en letra normal.
  - eb_hours y eb_until se buscan como el primer texto, el de más arriba, de la caja que los contiene (fondo o borde y radio de 12 px o más):
    así valen en la tarjeta de la v7.62 y en la cajita de la v7.64.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import EST, N_JS, RAIZ_JS, VIS_JS, a_pestana, abrir_hoja, cajitas, cerrar_hoja, solo_este  # noqa: E402

ROTULO_JS = "(k)=>{" + N_JS + VIS_JS + RAIZ_JS + """const L=(S&&S.lang)||'es';const t=I18N[L][k];if(typeof t!=='string')return {falta_clave:true};const T=n(t).toLowerCase();
 const caja=e=>{let x=e.parentElement;while(x&&x!==document.body){const q=getComputedStyle(x);if(((q.backgroundColor!=='rgba(0, 0, 0, 0)'&&q.backgroundColor!=='transparent')||parseFloat(q.borderTopWidth)>0)&&parseFloat(q.borderTopLeftRadius)>=12)return x;x=x.parentElement}return null};
 const primero=(e,c)=>{const w=document.createTreeWalker(c,NodeFilter.SHOW_TEXT);let tn,best=null;while(tn=w.nextNode()){if(!n(tn.textContent)||!vis(tn.parentElement))continue;const rg=document.createRange();rg.selectNodeContents(tn);const r=rg.getBoundingClientRect();if(r.width<0.5)continue;if(!best||r.top<best.top-0.5)best={top:r.top,el:tn.parentElement}}return best&&(best.el===e||e.contains(best.el))};
 const out=[];for(const e of raiz().querySelectorAll('*')){if(!vis(e))continue;if(n(e.textContent).toLowerCase()!==T)continue;if([...e.children].some(c=>n(c.textContent).toLowerCase()===T))continue;
   const c=caja(e);out.push({visto:n(e.innerText),primero:!!c&&primero(e,c),en_boton:!!e.closest('button,[role=button],a')})}
 return {dic:t,hay:out}}"""


def mayus(s):
    return s == s.upper() and s != s.lower()


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await nueva(W=390, H=844, est=EST(lang=lang), locale='es-CR' if lang == 'es' else 'en-US')
        dic = await pg.evaluate("(L)=>({eb_hours:I18N[L].eb_hours,eb_until:I18N[L].eb_until,eb_next:I18N[L].eb_next})", lang)
        R[f'info_{lang}_diccionario'] = dic
        R[f'ok_{lang}_diccionario_sin_cambiar'] = dic == ({'eb_hours': 'Tu deuda, en horas de trabajo', 'eb_until': 'Hasta tu día de pago', 'eb_next': 'Tu próximo pago'} if lang == 'es'
                                                         else {'eb_hours': 'Your debt, in hours of work', 'eb_until': 'Until payday', 'eb_next': 'Your next payment'})

        async def rotulo(k, tarjeta=False):
            d = await pg.evaluate(ROTULO_JS, k)
            if not tarjeta:
                return d, [x for x in d.get('hay', []) if x['primero']]
            L = [x for x in d.get('hay', []) if not x['en_boton']]
            return d, [x for x in L if x['primero']] or L

        await a_pestana(pg, 'today')
        for k, nom in (('eb_hours', 'horas'), ('eb_until', 'hasta')):
            d, L = await rotulo(k)
            R[f'info_{lang}_{nom}'] = d
            R[f'ok_control_{lang}_{nom}_esta'] = bool(L)
            # revisión independiente (17 oct, al pegar 6m): en la v7.63 las horas y «Hasta tu día de pago» siguen siendo tarjetas de Hoy (#hoursCard,
            # #untilCard) y 6m.7 dice que los rótulos de las tarjetas siguen en mayúscula; pasan a cajitas con P18 (v7.64). Mientras estén en esa
            # tarjeta se exige la mayúscula; en una cajita, la primera letra sola y sin espaciado.
            en_tarjeta = await pg.evaluate("(t)=>[...document.querySelectorAll('#hoursCard>.eyebrow,#untilCard>.eyebrow')].some(e=>e.textContent.trim().toLowerCase()===t.toLowerCase())", d.get('dic') or '')
            R[f'info_{lang}_{nom}_en_tarjeta_de_hoy'] = en_tarjeta
            if en_tarjeta:
                R[f'ok_{lang}_{nom}_tarjeta_en_mayuscula'] = bool(L) and all(mayus(x['visto']) for x in L)
                continue
            R[f'ok_{lang}_{nom}_solo_la_primera_en_mayuscula'] = bool(L) and all(x['visto'] == d['dic'] for x in L)
            # revisión a tamaño de iPhone (17 oct): en minúscula no lleva el espaciado de letras de las mayúsculas (.07em); se lee el estilo
            # de cada elemento que se ve con ese texto exacto
            esp = await pg.evaluate("""(t)=>[...document.querySelectorAll('#view *')].filter(e=>e.children.length===0&&e.offsetWidth>0&&e.innerText.trim()===t)
              .map(e=>getComputedStyle(e).letterSpacing)""", d['dic'])
            R[f'info_{lang}_{nom}_espaciado'] = esp
            R[f'ok_{lang}_{nom}_sin_espaciado_de_mayusculas'] = bool(esp) and all(x in ('normal', '0px') for x in esp)
        mayusculas = {'today': ['eb_next'], 'debts': ['eb_total', 'plan_h', 'plan_split_h'], 'savings': ['mn_left_eb', 'mn_month', 'eb_fund', 'st_year_t', 'agui_t']}
        caj = []
        for tab, keys in mayusculas.items():
            await a_pestana(pg, tab)
            caj += [(tab, g) for g in await cajitas(pg)]
            for k in keys:
                d, L = await rotulo(k, True)
                R[f'info_{lang}_{tab}_{k}'] = d
                R[f'ok_control_{lang}_{tab}_{k}_esta'] = bool(L)
                R[f'ok_{lang}_{tab}_{k}_en_mayuscula'] = bool(L) and all(mayus(x['visto']) for x in L)
        await a_pestana(pg, 'progress')
        caj += [('progress', g) for g in await cajitas(pg)]
        if await abrir_hoja(pg, 'una_deuda'):
            caj += [('una_deuda', g) for g in await cajitas(pg)]
            for k in ('dv_eb', 'history'):
                d, L = await rotulo(k, True)
                R[f'info_{lang}_hoja_deuda_{k}'] = d
                R[f'ok_control_{lang}_hoja_deuda_{k}_esta'] = bool(L)
                R[f'ok_{lang}_hoja_deuda_{k}_en_mayuscula'] = bool(L) and all(mayus(x['visto']) for x in L)
        else:
            R[f'ok_control_{lang}_hoja_deuda_abre'] = False
        await cerrar_hoja(pg)
        for h in ('entradas_y_salidas', 'y_si', 'el_camino', 'gasto_del_anio'):
            if await abrir_hoja(pg, h):
                caj += [(h, g) for g in await cajitas(pg)]
            await cerrar_hoja(pg)
        rot = [(donde, it['rotulo'], it['rotulo_visto']) for donde, g in caj for it in g['items'] if it['rotulo']]
        R[f'info_{lang}_cajitas_encontradas'] = rot
        R[f'ok_{lang}_rotulos_de_cajitas_en_minuscula'] = all(v == t and v[:1] == v[:1].upper() and not mayus(v) for _, t, v in rot)
        R[f'errores_{lang}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('p11', caso)
