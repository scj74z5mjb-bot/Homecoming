"""t65-p27 · spec 6n.5 a–h (P27; L32 4b; O1 «a»; 8f 13 A y 14 A; maqueta O) [Revisión R3], con 65-Q13 y 65-Q20 (v7.65.1): la cajita
«Siguiente paso» del ahorro, en Tu plata.

  - el rótulo y el monto grande no cambian: money(Math.ceil(paso));
  - debajo, «faltan {amount} · {month}» (sav_miss_when): {amount} = Math.ceil(paso − ahorro); {month} = el mes de {when} de sav_goal (el primero
    del mes de hoy más Math.ceil(lo que falta ÷ ahorro al mes) meses), corto: «ago. 2027», «set. 2027» (8e 11 B; en inglés «Aug 2027», «Sep 2027»);
  - sin mes (ahorro al mes menor que 1, o más de 600 meses, la rama de sav_goal_nomo): solo «faltan {amount}» (sav_miss);
  - con el ahorro en el último paso, sin «faltan» (h);
  - una línea con el «·» si cabe; si no, dos renglones sin el «·» (arriba «faltan {amount}», abajo el mes). Se mide al dibujar y al cambiar el
    ancho: aquí, si va en dos, se comprueba que la línea entera no cabía en el ancho de la cajita; si va en una, que no se sale. Se abre a 320 y se
    pasa a 440 sin recargar (y al revés), y tiene que quedar igual que abriendo en ese ancho;
  - la frase larga (sav_goal) sigue en la hoja que abre la cajita (g); v7.66.2 (spec 6r.4 a y p): la hoja lleva cajitas en vez de la frase, con los
    mismos números: «Te faltan» ₡250,000, «Ahorro al mes» ₡20,000 y «Llegás» con el mes en corto y mayúscula («Nov. 2027»; EN «Nov 2027»);
  - el «·» va derecho, sin cursiva (revisión de la v7.65.1; con c3bd8db falla: iba en un <i>).
Lo esperado sale de un modelo escrito aquí desde el spec (pasos: lo básico × 12 ÷ 52, × 1, × 2, × 3; el siguiente es el primero que el ahorro no
alcanza, con media centésima de tolerancia, como siguiente_escalon de la v7.64). Los meses cortos se copian del spec (8e 11 B).
Con 015aad1 falla: la cajita no tiene línea debajo del monto.
Mutantes que tiene que agarrar: {amount} = el paso entero; Math.floor en vez de Math.ceil; el mes largo; siempre una línea.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, js, t, money, esperar, RENGLONES_JS  # noqa: E402

TX = {'es': {'when': 'faltan {amount} · {month}', 'miss': 'faltan {amount}'}, 'en': {'when': '{amount} to go · {month}', 'miss': '{amount} to go'}}
ABBR = {'es': 'ene.,feb.,mar.,abr.,may.,jun.,jul.,ago.,set.,oct.,nov.,dic.'.split(','), 'en': 'Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec'.split(',')}
HOY = (2026, 10)


def modelo(e, lang):
    """(monto grande, línea de abajo o '' ) según 6n.5."""
    ess, f, mo = e['essentials'], e['fund']['balance'], e['fund'].get('monthly', 0)
    pasos = [ess * 12 / 52, ess, ess * 2, ess * 3]
    sig = next((x for x in pasos if f < x - .005), None)
    if sig is None:
        return money(math.ceil(ess * 3)), ''
    falta = math.ceil(sig - f)
    n = math.ceil(falta / mo) if mo >= 1 else None
    if n is None or n > 600:
        return money(math.ceil(sig)), TX[lang]['miss'].replace('{amount}', money(falta))
    y, m = HOY[0], HOY[1] - 1 + n
    y, m = y + m // 12, m % 12
    return money(math.ceil(sig)), TX[lang]['when'].replace('{amount}', money(falta)).replace('{month}', f'{ABBR[lang][m]} {y}')


def est(nombre):
    e = EST()
    F = e['fund']
    if nombre == 'nov':            # 150,000 de 400,000 con 20,000 al mes: 250,000, 13 meses → nov. 2027
        pass
    elif nombre == 'ago':          # con 25,000 al mes: 10 meses → ago. 2027
        F['monthly'] = 25000
    elif nombre == 'sept':         # 180,000: faltan 220,000, 11 meses → set. 2027
        F['balance'] = 180000
    elif nombre == 'semana':       # sin ahorro: el paso de una semana, 92,307.69 → 92,308; 5 meses → mar. 2027
        F['balance'] = 0
    elif nombre == 'centimos':     # 100.40: faltan 92,207.29 → 92,208
        F['balance'] = 100.40
    elif nombre == 'lo_basico_con_centimos':   # lo básico 333,333.33 y 333,000 ahorrados: el paso de un mes, faltan 333.33 → 334; 1 mes → nov. 2026
        e['essentials'] = 333333.33; F['balance'] = 333000
    elif nombre == 'dic_a_ene':    # 3 meses → ene. 2027 (cambia el año)
        F['balance'] = 340000
    elif nombre == 'sin_al_mes':   # ahorro al mes 0 → sin mes
        F['monthly'] = 0
    elif nombre == 'al_mes_menos_de_1':
        F['monthly'] = 0.5
    elif nombre == 'mas_de_600':   # 1 al mes: 250,000 meses
        F['monthly'] = 1
    elif nombre == 'ultimo_paso':  # ya tiene los 3 meses
        F['balance'] = 1200000
    elif nombre == 'paso_2':       # 500,000: el paso de dos meses (800,000), faltan 300,000 → 15 meses → ene. 2028
        F['balance'] = 500000
    return e


CASOS = ['nov', 'ago', 'sept', 'semana', 'centimos', 'lo_basico_con_centimos', 'dic_a_ene', 'sin_al_mes', 'al_mes_menos_de_1', 'mas_de_600', 'ultimo_paso', 'paso_2']

LEER_JS = RENGLONES_JS + r"""
const c=document.getElementById('savNext');if(!c)return null;c.scrollIntoView({block:'center'});
const num=c.querySelector('.num'),sub=c.querySelector('.sub');
const visTxt=e=>{let s='';const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let tn;while(tn=w.nextNode()){const p=tn.parentElement;if(!vis(p))continue;s+=tn.textContent}return n(s)};
let partes=null,cabia=null;
if(sub){const tops=[];const L=[];const w=document.createTreeWalker(sub,NodeFilter.SHOW_TEXT);let tn;
  while(tn=w.nextNode()){if(!vis(tn.parentElement))continue;const s=tn.textContent;for(let i=0;i<s.length;i++){const rg=document.createRange();rg.setStart(tn,i);rg.setEnd(tn,i+1);const q=[...rg.getClientRects()].find(q=>q.width>0);if(!q)continue;
    let k=tops.findIndex(t=>Math.abs(t-q.top)<3);if(k<0){tops.push(q.top);L.push('');k=tops.length-1}L[k]+=s[i]}}
  const ord=tops.map((t,i)=>[t,n(L[i])]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);partes=ord;
  const prueba=document.createElement('span');prueba.textContent=arg;prueba.style.cssText='position:absolute;visibility:hidden;white-space:nowrap';sub.appendChild(prueba);
  cabia=prueba.getBoundingClientRect().width<=sub.clientWidth+.5;prueba.remove()}
return {rotulo:n((c.querySelector('.eyebrow')||{}).textContent||''),monto:num?n(num.textContent):null,linea:sub?visTxt(sub):'',renglones:sub?renglones(sub):0,partes,
  cabia_en_una:cabia,dentro:sub?(sub.scrollWidth<=sub.clientWidth+1&&sub.getBoundingClientRect().right<=c.getBoundingClientRect().right+.5):true,desborda:desbordaPagina()}"""


def revisar(R, k, d, linea, lang):
    """La línea de abajo: el texto, y una o dos líneas según quepa (6n.5 b, 65-Q13, 65-Q20)."""
    if not linea:
        R[f'ok_{k}_sin_faltan'] = d['linea'] == ''
        return
    if ' · ' not in linea:
        R[f'ok_{k}_linea'] = d['linea'] == linea and d['renglones'] == 1
        return
    a, b = linea.split(' · ')
    if d['renglones'] == 1:
        R[f'ok_{k}_una_linea_con_punto'] = d['linea'] == linea
        R[f'ok_{k}_una_linea_cabe'] = bool(d['cabia_en_una'])
    else:
        R[f'ok_{k}_dos_renglones_sin_punto'] = d['renglones'] == 2 and d['partes'] == [a, b]
        R[f'ok_{k}_dos_porque_no_cabia'] = d['cabia_en_una'] is False
    R[f'ok_{k}_no_se_sale'] = bool(d['dentro'])


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        for nombre in CASOS:
            k = f'{lang}_{nombre}'
            e = est(nombre); e['lang'] = lang
            grande, linea = modelo(e, lang)
            R[f'info_{k}_modelo'] = [grande, linea]
            ctx, pg, errs = await nueva(390, 844, est=e)
            await a_pestana(pg, 'progress')  # v7.82 · spec 6w.7: «Siguiente paso» pasó a Progreso
            d = await pg.evaluate(js(LEER_JS), linea)
            R[f'info_{k}'] = d
            R[f'ok_control_{k}_cajita'] = d is not None
            if d:
                R[f'ok_{k}_rotulo'] = d['rotulo'] == await t(pg, 'goal_done' if nombre == 'ultimo_paso' else 'sav_next_eb')
                R[f'ok_{k}_monto_grande'] = d['monto'] == grande
                revisar(R, k, d, linea, lang)
            if nombre == 'nov':   # el «·» de la línea va derecho, como el resto (revisión de la v7.65.1: salía en cursiva por un <i>)
                R[f'ok_{k}_punto_sin_cursiva'] = await pg.evaluate("()=>{const s=document.querySelector('#savNext .sub');return !!s&&!!s.querySelector('.mw-dot')&&!s.querySelector('i,em')&&[s,...s.querySelectorAll('*')].every(x=>getComputedStyle(x).fontStyle==='normal')}")
            if nombre == 'nov':   # g, con 6r.4 a (v7.66.2): la hoja lleva las cajitas con lo de la frase larga (sav_goal), el mes en corto con mayúscula
                await pg.click('#savNext'); await esperar(pg, 650)
                caj = await pg.evaluate("()=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return [];return [...s.querySelectorAll('#snRows .runway')].map(c=>[c.firstElementChild.firstChild.textContent,c.querySelector('strong').textContent].map(x=>x.replace(/[\\u00a0\\u202f]/g,' ').trim()))}")   # v7.101 · spec 6ba.9 1 a: la hoja «Siguiente paso» es de filas (#snRows .runway: rótulo y número), ya no de cajitas (.eyebrow y .num); mismas cuatro, mismo orden
                corto = {'es': 'Nov. 2027', 'en': 'Nov 2027'}[lang]
                R[f'info_{k}_hoja'] = caj
                R[f'ok_{k}_hoja_cajitas_con_lo_de_la_frase'] = [money(250000), money(20000), corto] == [c[1] for c in caj if len(c) > 1][1:4] and await t(pg, 'sav_goal') is not None
            R[f'errores_{k}'] = errs; await ctx.close()
        # anchos: 320, 375, 390, 440 y cambiar el ancho sin recargar (65-Q13)
        for nombre in ('nov', 'sept', 'paso_2'):
            e = est(nombre); e['lang'] = lang
            grande, linea = modelo(e, lang)
            vistos = {}
            for W, H in ((320, 568), (375, 667), (390, 844), (440, 956)):
                k = f'{lang}_{nombre}_{W}'
                ctx, pg, errs = await nueva(W, H, est=e)
                await a_pestana(pg, 'progress')  # v7.82 · spec 6w.7: «Siguiente paso» pasó a Progreso
                d = await pg.evaluate(js(LEER_JS), linea)
                R[f'info_{k}'] = d; vistos[W] = d and d['renglones']
                if d:
                    revisar(R, k, d, linea, lang)
                R[f'ok_{k}_sin_desborde'] = bool(d) and d['desborda'] is False
                R[f'errores_{k}'] = errs; await ctx.close()
            R[f'info_{lang}_{nombre}_renglones_por_ancho'] = vistos
            for W0, W1 in ((320, 440), (440, 320)):
                k = f'{lang}_{nombre}_{W0}_a_{W1}'
                ctx, pg, errs = await nueva(W0, 568 if W0 == 320 else 956, est=e)
                await a_pestana(pg, 'progress')  # v7.82 · spec 6w.7: «Siguiente paso» pasó a Progreso
                await pg.set_viewport_size({'width': W1, 'height': 568 if W1 == 320 else 956}); await esperar(pg, 500)
                d = await pg.evaluate(js(LEER_JS), linea)
                R[f'info_{k}'] = d
                if d:
                    revisar(R, k, d, linea, lang)
                    R[f'ok_{k}_igual_que_abriendo_en_{W1}'] = d['renglones'] == vistos.get(W1)
                R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p27', caso)
