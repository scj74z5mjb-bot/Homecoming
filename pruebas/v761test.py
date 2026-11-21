"""v761test.py · puntos de la v7.61 que cambian textos y campos (spec «Decidido en el cierre de v7.60» 8; «Decidido el 12 oct (noche): tanda 2» 11, 12, 13;
«Para la v7.61» 14, 15, 16). Un caso por punto, cada uno con su prueba que falla con el commit anterior (se corre con APP=carpeta de esa versión).
Uso:  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v761test.py [carpeta-de-la-app]    (o APP=carpeta)
      SOLO=p08 python v761test.py          uno o varios (SOLO=p08,p16)
Reloj fijo (viernes 2 de octubre de 2026). Claves «ok_*»: deben ser verdaderas; «ok_control_*»: lo que no debe cambiar; «errores*»: vacíos. Termina con assert.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lista6l'))
from _comun import *   # noqa: E402

RELOJ = '2026-10-02T10:00:00-06:00'
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]

# tres deudas: las dos más caras empatadas al 36 % y la más pequeña barata; la bola de nieve y la avalancha empiezan por deudas distintas
W5 = [deuda('c', 'Tarjeta Chica', 'card', 300000, 15000, 5, apr=10), deuda('a', 'Tarjeta A', 'card', 2000000, 70000, 10, apr=36),
      deuda('b', 'Préstamo B', 'loan', 2400000, 80000, 20, apr=36)]
# la misma forma con la tasa de arriba clara (40 %, sin empate)
CLARA = [deuda('c', 'Tarjeta Chica', 'card', 300000, 15000, 5, apr=10), deuda('a', 'Tarjeta A', 'card', 2000000, 70000, 10, apr=40),
         deuda('b', 'Préstamo B', 'loan', 2400000, 80000, 20, apr=20)]
# la tasa de arriba es supuesta («No la sé»), sin empate
SUPUESTA = [deuda('c', 'Tarjeta Chica', 'card', 300000, 15000, 5, apr=10), deuda('a', 'Tarjeta A', 'card', 2000000, 70000, 10, apr=36.48, aprUnknown=True, aprAssumed=True),
            deuda('b', 'Préstamo B', 'loan', 2400000, 80000, 20, apr=14)]


def quiere(nombre):
    return not SOLO or nombre in SOLO


async def paso4_avalancha(pg, debts, budget, lang):
    """Inyecta las deudas con el plan sin armar, llega al paso 4 y mira el camino «avalancha» (como las pruebas de v7.58: wiz.picked solo lo fijan las pruebas)."""
    await inyectar(pg, estado(debts, planDone=False, budget=budget, lang=lang))
    await abrir_armar_plan(pg)
    ok = await wiz_hasta(pg, 4)
    await pg.evaluate("wiz.pick='avalanche';wiz.picked=true;render()"); await esperar(pg, 400)
    return ok, await txt(pg, '.wiz')


async def p08(nueva):
    """Punto 8: paso 4, «la más cara» con empate de tasas o tasa poco clara: solo el ahorro, sin «Es la que cobra más intereses (…)»."""
    R = {}
    FR = {'es': dict(ahorro='Te ahorra ₡132,441 de intereses frente a empezar por la más pequeña.', casi='Da casi igual por cuál empecés.',
                     porque='cobra más intereses', costs='Empezar por la más pequeña te ahorraría ₡5,000 de intereses.'),
          'en': dict(ahorro='It saves you ₡132,441 in interest compared with starting with the smallest.', casi='It hardly matters which one you start with.',
                     porque='charges the most interest', costs='Starting with the smallest would save you ₡5,000 in interest.')}
    for lang, loc in (('es', 'es-CR'), ('en', 'en-US')):
        ctx, pg, errs = await nueva(reloj=RELOJ, reducir=True, locale=loc)
        f = FR[lang]
        # empate de tasas, la avalancha ahorra
        ok, t4 = await paso4_avalancha(pg, W5, 200000, lang); R[f'p08_{lang}_empate_ahorra'] = t4
        R[f'ok_p08_{lang}_empate_ahorra_llego'] = ok
        R[f'ok_p08_{lang}_empate_ahorra_solo_el_ahorro'] = f['ahorro'] in t4 and f['porque'] not in t4.lower() and '36' not in t4
        # empate de tasas, casi igual
        ok, t4 = await paso4_avalancha(pg, W5, 165000, lang); R[f'p08_{lang}_empate_casi'] = t4
        R[f'ok_p08_{lang}_empate_casi_igual'] = ok and f['casi'] in t4 and f['porque'] not in t4.lower() and '36' not in t4
        # tasa supuesta («No la sé») en la de arriba
        ok, t4 = await paso4_avalancha(pg, SUPUESTA, 200000, lang); R[f'p08_{lang}_supuesta'] = t4
        R[f'ok_p08_{lang}_supuesta_sin_el_porque'] = ok and f['porque'] not in t4.lower() and ('Te ahorra ₡' in t4 or 'It saves you ₡' in t4 or f['casi'] in t4)
        # control: la tasa de arriba clara sigue con su porqué
        ok, t4 = await paso4_avalancha(pg, CLARA, 200000, lang); R[f'p08_{lang}_clara'] = t4
        R[f'ok_control_p08_{lang}_clara_sigue_con_el_porque'] = ok and f['porque'] in t4.lower() and '40' in t4
        # «aun así, empezar por la más pequeña costaría menos»: no sale con el motor normal; se llama a wizWhy con un ahorro negativo (y con «de las que anotaste»)
        for onb in (False, True):
            s = await pg.evaluate("""([onb])=>{const W=wizAll(),me=W[1],A=simulate(W,wiz.budget,'avalanche');return wizWhy('avalanche',me,A,-5000,-1,false,null,null,false,false,false,true,false,onb)}""", [onb])
            s = limpio(s); R[f'p08_{lang}_costs_onb{int(onb)}'] = s
            R[f'ok_p08_{lang}_costs_onb{int(onb)}'] = s == f['costs'] and f['porque'] not in s.lower()
        R[f'errores_p08_{lang}'] = errs; await ctx.close()
    return R


# ---------------------------------------------------------------- p16 · N58-5: «36%» sin espacio en las seis claves del paso 4
SEIS = ['wz4_why_aval', 'wz4_why_aval_tiny', 'wz4_why_aval_costs', 'wz4_why_aval_onb', 'wz4_why_aval_tiny_onb', 'wz4_why_aval_costs_onb']
TRECE = sorted(['demo_cards_b', 'demo_house_b', 'demo_cuotas_b', 'ob_reveal_hint', 'tip05', 'tip23', 'st_rate_b', 'apr_note', 'wz_rate_unknown_h',
                'pay_int_est_card', 'pay_int_est_loan', 'pay_int_est_guess', 'pay_int_est_assumed'])
CLARA = [deuda('c', 'Tarjeta Chica', 'card', 300000, 15000, 5, apr=10), deuda('a', 'Tarjeta A', 'card', 2000000, 70000, 10, apr=40),
         deuda('b', 'Préstamo B', 'loan', 2400000, 80000, 20, apr=20)]
ESP_ANTES_PCT = r"[0-9}\)]([ \u00a0\u202f])%"


async def p16(nueva):
    """Punto 16: el paso 4 en español escribe «({apr}% al año)», sin espacio (común ni U+00A0) antes de «%»; los otros 13 textos con espacio no se tocan;
    el inglés no cambia. Se lee el paso 4 de verdad (aval y casi igual, tasa de arriba clara) y, para «aun así» y «de las que anotaste», que el motor
    no arma con deudas normales, las seis claves por el diccionario y por wizWhy."""
    R = {}
    ctx, pg, errs = await nueva(reloj=RELOJ, reducir=True, locale='es-CR')
    for nom, bud in (('aval', 200000), ('tiny', 4000000)):
        ok, t4 = await paso4_avalancha(pg, CLARA, bud, 'es'); R[f'p16_es_pantalla_{nom}'] = t4
        R[f'ok_p16_es_pantalla_{nom}_llego_y_dice_la_tasa'] = ok and 'Cobra más intereses (40% al año).' in t4
        R[f'ok_p16_es_pantalla_{nom}_sin_espacio_antes_de_pct'] = not re.search(ESP_ANTES_PCT, await pg.evaluate("()=>document.querySelector('.wiz').innerText"))
    d = await pg.evaluate("""([seis,re_])=>{const r=new RegExp(re_),o={};for(const k of seis){const v=I18N.es[k];o[k]=[v,r.test(v)]}
      const otros=Object.keys(I18N.es).filter(k=>typeof I18N.es[k]==='string'&&r.test(I18N.es[k])&&!seis.includes(k)).sort();
      const en=seis.map(k=>I18N.en[k]);return {o,otros,en}}""", [SEIS, ESP_ANTES_PCT])
    for k in SEIS:
        R[f'ok_p16_es_{k}_sin_espacio'] = d['o'][k][1] is False and '{apr}% al año' in d['o'][k][0]
    R['p16_otros_con_espacio'] = d['otros']
    # v7.65 · spec 6n.2 (P31; N58-5 «b»; O10 A): las 13 que en la v7.61 se dejaban con espacio ahora también van pegadas: no queda ninguna
    R['ok_p16_los_otros_13_ya_sin_espacio'] = d['otros'] == []
    R['ok_control_p16_en_sigue_igual'] = all('{apr}% a year' in v for v in d['en'])
    # lo que dice wizWhy con la tasa de arriba clara, sin y con «de las que anotaste», en las tres frases
    for onb in (False, True):
        for nom, dif, dh in (('aval', 5000, 5), ('tiny', 10, 0), ('costs', -5000, -1)):
            s_ = limpio(await pg.evaluate("""([onb,dif,dh])=>{const W=wizAll(),me=W[1],A=simulate(W,wiz.budget,'avalanche');return wizWhy('avalanche',me,A,dif,dh,false,null,null,false,false,false,false,false,onb)}""", [onb, dif, dh]))
            R[f'p16_wizwhy_{nom}_onb{int(onb)}'] = s_
            R[f'ok_p16_wizwhy_{nom}_onb{int(onb)}'] = '(40% al año)' in s_ and not re.search(ESP_ANTES_PCT, s_)
    R['errores_p16_es'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(reloj=RELOJ, reducir=True, locale='en-US')
    ok, t4 = await paso4_avalancha(pg, CLARA, 200000, 'en'); R['p16_en_pantalla'] = t4
    R['ok_control_p16_en_pantalla'] = ok and 'It charges the most interest (40% a year).' in t4
    R['errores_p16_en'] = errs; await ctx.close()
    return R


# ---------------------------------------------------------------- p13 · «twice a month» en inglés
H3_EN = 'Paid twice a month: add both. If it changes, use a slow month.'
SAL_EN = 'If you are paid twice a month, add both.'   # v7.66 · spec 6o.2 a (C9, C11): de sal_hint queda solo la quincena, ing_quin (el resto sale de la hoja)
H3_ES = 'Quincena: sumá las dos. Si cambia, poné un mes flojo.'   # v7.65 · spec 6n.9, anexo A n.º 23
SAL_ES = 'Si te pagan por quincena, sumá las dos.'   # v7.66 · ing_quin; antes sal_hint con «mes flojo» y «negocio»


async def p13(nueva):
    """Punto 13: en inglés, «every two weeks» (26 pagos) no es la quincena (24); las dos frases dicen «twice a month», tal cual el spec; el español no cambia.
    Se leen en pantalla: la pregunta 3 de la bienvenida y la hoja del salario en Ajustes, en inglés y en español."""
    R = {}
    ctx, pg, errs = await nueva(reloj=RELOJ, reducir=True, locale='es-CR')
    pill = pg.locator('#langPill')
    if await pill.count():
        await pill.click(); await esperar(pg, 400)
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    if await pg.locator('#onbName').count():
        await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
    for v in ('100000', '50000'):
        await pg.fill('#onbIn', v); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    R['p13_en_bienvenida_p3'] = await txt(pg, '.onb-note3')
    R['ok_p13_en_bienvenida_p3'] = R['p13_en_bienvenida_p3'] == H3_EN
    await ctx.close()
    ctx, pg, errs2 = await nueva(reloj=RELOJ, reducir=True, locale='en-US')
    await inyectar(pg, estado([deuda('a', 'Card', 'card', 300000, 15000, 5)], lang='en'))
    await abrir_ajustes(pg); await pg.click('[data-action=set-f][data-k=sal]'); await esperar(pg, 500)
    R['p13_en_ajustes_salario'] = await txt(pg, '#sheetBody .hint')
    R['ok_p13_en_ajustes_salario'] = R['p13_en_ajustes_salario'] == SAL_EN
    d = await pg.evaluate("()=>({es:[I18N.es.ob_h3note,I18N.es.ing_quin],en:Object.entries(I18N.en).filter(([k,v])=>typeof v==='string'&&/two weeks|biweekly|fortnight/i.test(v)).map(e=>e[0])})")
    R['ok_p13_es_no_cambia'] = d['es'] == [H3_ES, SAL_ES]
    R['p13_en_con_dos_semanas'] = d['en']
    R['ok_p13_en_ninguna_dice_every_two_weeks'] = d['en'] == []
    R['errores_p13_en'] = errs + errs2; await ctx.close()
    return R


# ---------------------------------------------------------------- p11 · pegar sobre un campo que dice «0»
async def pegar_en(pg, ctx, sel, antes, pegado, pos='fin', seleccion=False):
    """Deja el campo con `antes` SIN foco (como lo llena la app al abrir una hoja), lo toca (foco, cursor al final o al principio, o todo seleccionado),
    pone `pegado` en el portapapeles y pega con Ctrl+V (inputType insertFromPaste). Devuelve el valor que queda."""
    await pg.evaluate("([q,v])=>{const e=document.querySelector(q);e.blur();e.value=v}", [sel, antes])
    await pg.evaluate("([q,p,all])=>{const e=document.querySelector(q);e.focus();if(all)e.select();else{const n=p==='fin'?e.value.length:0;e.setSelectionRange(n,n)}}", [sel, pos, seleccion])
    await pg.evaluate("(v)=>navigator.clipboard.writeText(v)", pegado)
    await pg.keyboard.press('Control+V'); await esperar(pg, 150)
    return await pg.evaluate("(q)=>document.querySelector(q).value", sel)


async def p11(nueva):
    """Punto 11: si el campo de monto dice exactamente «0», lo pegado lo reemplaza («5,000», no «05,000»), igual que al teclear. Un número pegado en un campo vacío o con otro
    valor sigue igual (los 20 dígitos de V750-5). Ctrl+V de verdad (insertFromPaste) en Chromium; no comprobado con WebKit (Playwright no le da portapapeles) ni en un iPhone."""
    R = {}
    ctx, pg, errs = await nueva(reloj=RELOJ, reducir=True)
    await ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    await inyectar(pg, estado([deuda('a', 'Card', 'card', 300000, 15000, 5)], essentials=0, budget=15000))
    await abrir_ajustes(pg); await pg.click('[data-action=set-f][data-k=ess]'); await esperar(pg, 500)
    sel = '#sEss'
    R['p11_campo_antes'] = await pg.evaluate("(q)=>document.querySelector(q).value", sel)
    for pegado, queda in (('5000', '5,000'), ('5', '5'), ('₡1,500,000', '1,500,000'), ('1.234,56', '1,234.56'), ('520.000', '520,000'), ('1.5000', '1.50'), ('0', '0'), ('12abc', '12')):
        for pos in ('fin', 'ini'):
            v = await pegar_en(pg, ctx, sel, '0', pegado, pos); R[f'p11_cero_pegar_{pegado}_{pos}'] = v
            R[f'ok_p11_cero_pegar_{pegado}_{pos}'] = v == queda
    # un texto sin ningún número no borra el 0
    v = await pegar_en(pg, ctx, sel, '0', 'abc'); R['ok_control_p11_cero_pegar_abc'] = v == '0'
    # v7.116 · 6bu.2 b y c (Wil, b1-1 y b2-1, «No guardar y avisar»): lo pegado sin número no entra (el campo sigue en «0») y ahora avisa `num_bad` en el `toast` (sEss no tiene línea de error)
    R['p11_cero_pegar_abc_aviso'] = await pg.evaluate("()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent.trim():null}")
    R['ok_p11_cero_pegar_abc_num_bad'] = R['p11_cero_pegar_abc_aviso'] == 'No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.'
    # con el 0 seleccionado, ya reemplazaba
    v = await pegar_en(pg, ctx, sel, '0', '5000', seleccion=True); R['ok_control_p11_cero_seleccionado'] = v == '5,000'
    # controles: lo que NO cambia
    v = await pegar_en(pg, ctx, sel, '', '01234567890123456789'); R['p11_vacio_20'] = v
    R['ok_control_p11_vacio_siguen_los_20_digitos'] = re.sub(r'\D', '', v) == '01234567890123456789'
    v = await pegar_en(pg, ctx, sel, '', '5000'); R['ok_control_p11_vacio_5000'] = v == '5,000'
    v = await pegar_en(pg, ctx, sel, '7', '5'); R['ok_control_p11_otro_valor_se_junta'] = v == '75'
    v = await pegar_en(pg, ctx, sel, '12', '34'); R['ok_control_p11_12_y_34'] = v == '1,234'
    v = await pegar_en(pg, ctx, sel, '0.5', '5'); R['ok_control_p11_cero_punto_cinco'] = v == '0.55'
    # teclear sobre el 0 sigue igual (D3, 8 oct)
    await pg.evaluate("([q,v])=>{const e=document.querySelector(q);e.blur();e.value=v}", [sel, '0'])
    await pg.evaluate("(q)=>{const e=document.querySelector(q);e.focus();e.setSelectionRange(1,1)}", sel)
    await pg.keyboard.type('5000'); await esperar(pg, 100)
    R['ok_control_p11_teclear_sigue'] = await pg.evaluate("(q)=>document.querySelector(q).value", sel) == '5,000'
    R['errores_p11'] = errs; await ctx.close()
    # la bienvenida: se tecleó «0» en la pregunta y se pega encima
    ctx, pg, errs = await nueva(reloj=RELOJ, reducir=True)
    await ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    if await pg.locator('#onbName').count():
        await pg.click('[data-action=onb-skip]'); await esperar(pg, 350)
    await pg.fill('#onbIn', '0'); await pg.evaluate("()=>{const e=document.getElementById('onbIn');e.focus();e.setSelectionRange(1,1)}")
    await pg.evaluate("(v)=>navigator.clipboard.writeText(v)", '250000'); await pg.keyboard.press('Control+V'); await esperar(pg, 150)
    R['p11_bienvenida'] = await pg.evaluate("()=>document.getElementById('onbIn').value")
    R['ok_p11_bienvenida_pegar_250000_sobre_0'] = R['p11_bienvenida'] == '250,000'
    R['errores_p11_bienvenida'] = errs; await ctx.close()
    return R


# ---------------------------------------------------------------- p12 · el marco del recorrido deja aire debajo
# renglones de #view que el borde de arriba o de abajo de la caja iluminada (#tourHole) corta a la mitad (más de 2 px adentro de un lado y del otro)
CORTADOS = """()=>{const h=document.getElementById('tourHole');if(!h||h.hidden)return null;const hr=h.getBoundingClientRect(),out=[];
 const w=document.createTreeWalker(document.getElementById('view'),NodeFilter.SHOW_TEXT);let n;
 while(n=w.nextNode()){if(!n.textContent.trim())continue;const p=n.parentElement;if(!p||!p.getClientRects().length)continue;const r=document.createRange();r.selectNodeContents(n);
  for(const q of r.getClientRects()){if(q.height<4||q.width<2)continue;if(q.right<hr.left||q.left>hr.right)continue;
   for(const [nm,y] of [['arriba',hr.top],['abajo',hr.bottom]]){if(y>q.top+2&&y<q.bottom-2)out.push(nm+' '+Math.round(y)+' corta «'+n.textContent.trim().slice(0,28)+'» ('+Math.round(q.top)+'–'+Math.round(q.bottom)+')')}}}
 return {caja:[Math.round(hr.left),Math.round(hr.top),Math.round(hr.right),Math.round(hr.bottom)],cortados:out,tarjeta:Math.round(document.getElementById('tour').getBoundingClientRect().top)}}"""
DOS_DEUDAS = [deuda('a', 'Tarjeta', 'card', 300000, 55000, 5, apr=36), deuda('b', 'Prestamo', 'loan', 900000, 0, 20, apr=20)]
UNA_DEUDA = [deuda('a', 'Tarjeta', 'card', 300000, 55000, 5, apr=36)]
IGUALES = [deuda('a', 'Tarjeta A', 'card', 300000, 20000, 5, apr=36), deuda('b', 'Tarjeta B', 'card', 800000, 30000, 20, apr=36)]
# (nombre, deudas, pagos, presupuesto, pestaña, pasos)
P12_ESCENAS = [('dos deudas, lo de más', DOS_DEUDAS, [], 100000, 'debts', (0, 1)), ('dos deudas, solo los pagos', DOS_DEUDAS, [], 55000, 'debts', (0, 1)),
               ('dos tarjetas iguales', IGUALES, [], 100000, 'debts', (0, 1)), ('una deuda', UNA_DEUDA, [], 80000, 'debts', (0, 1)),
               ('tarrito con un pago', DOS_DEUDAS, [pago('p1', 'a', '2026-10-01', 50000, 0)], 100000, 'progress', (0,)),
               ('tarrito vacío', DOS_DEUDAS, [], 100000, 'progress', (0,)),
               ('tarrito con varios pagos', DOS_DEUDAS, [pago('p1', 'a', '2026-08-01', 50000, 0), pago('p2', 'a', '2026-09-01', 80000, 0), pago('p3', 'b', '2026-10-01', 120000, 0)], 100000, 'progress', (0,))]


async def p12(nueva):
    """Punto 12: el marco que ilumina deja aire debajo, en Deudas (paso que ilumina «Tu plan» y el paso 2) y en Progreso paso 1: a 320, 360 y 390 px ni el borde de
    abajo ni el de arriba de la caja corta un renglón de texto. Se mide la caja del recorrido de verdad (#tourHole) contra los renglones de #view (rangos de cada texto)."""
    R = {}
    for W in (390, 360, 320):
        for nombre, deudas, pagos, presu, tab_, pasos in P12_ESCENAS:
            for i in pasos:
                ctx, pg, errs = await nueva(reloj=RELOJ, reducir=True, W=W, H=844)
                await inyectar(pg, estado(deudas, payments=pagos, budget=presu))
                await pg.evaluate(f"()=>{{tab='{tab_}';render();startTour('{tab_}',{i})}}"); await esperar(pg, 1500)
                d = await pg.evaluate(CORTADOS); k = f'{W}_{nombre}_paso{i + 1}'
                R[f'p12_{k}'] = d
                R[f'ok_p12_{k}_sin_renglones_cortados'] = d is not None and d['cortados'] == []
                R[f'errores_p12_{k}'] = errs; await ctx.close()
    return R


# ---------------------------------------------------------------- p15 · W22: la barra del ahorro de emergencia no se reinicia
MUESTREO = """()=>{window.__bar=[];window.__t0=performance.now();(function l(){const i=document.querySelector('.fundbar i');if(i){const p=i.parentElement.getBoundingClientRect().width||1;
  __bar.push([Math.round(performance.now()-__t0),Math.round(i.getBoundingClientRect().width/p*1000)/10]);}requestAnimationFrame(l)})()}"""
P15_DEUDAS = [deuda('a', 'Tarjeta', 'card', 300000, 55000, 5, apr=36), deuda('b', 'Prestamo', 'loan', 900000, 0, 20, apr=20)]


async def p15_abrir(nueva, reducir=False):
    ctx, pg, errs = await nueva(reloj=None, reducir=reducir)
    await inyectar(pg, estado(P15_DEUDAS, fund={'balance': 150000, 'monthly': 20000}, essentials=400000, budget=100000))
    await ir(pg, 'progress'); await esperar(pg, 1600)   # v7.82 · spec 6w.7: la barra del ahorro está en Progreso (tarjeta #fundProg); en Tu plata ya no hay barra
    await pg.evaluate(MUESTREO)
    return ctx, pg, errs


async def barra(pg, ms=1600):
    """Espera `ms` y devuelve las muestras [ms, % de ancho de la barra] desde la última vez que se vaciaron."""
    await esperar(pg, ms)
    return await pg.evaluate("window.__bar.splice(0)")


async def p15(nueva):
    """Punto 15 (W22): tocar «Ya pagué», o cualquier cosa que no cambie el ahorro, no vuelve a animar la barra desde cero; la barra se mueve solo cuando cambia lo ahorrado, y desde
    donde estaba. El caso en la app (hallado al buscarlo): en Tu plata, «Tus deudas» abre la hoja del mes con «Ya pagué»; al anotar el pago Tu plata se dibuja otra vez y la barra
    del ahorro (12 % aquí) bajaba a 0 y volvía a subir. Se mide el ancho real de la barra cuadro por cuadro (rAF). Controles: llegar a Tu plata desde otra pestaña sigue animando desde 0."""
    R = {}
    # 1) el caso de Wilmer: Tu plata → Tus deudas → Ya pagué → Anotar el pago
    ctx, pg, errs = await p15_abrir(nueva)
    R['p15_reposo'] = (await barra(pg, 200))[-1][1]
    await pg.evaluate("shMonth()"); await esperar(pg, 700)   # v7.82: desde Progreso no hay fila «Tus deudas»; se abre la misma hoja del mes
    await pg.click('#mpPay'); await esperar(pg, 700)   # v7.64 · P23: un solo «Ya pagué», que anota la fila elegida (la primera pendiente)
    await pg.evaluate("window.__bar.length=0")
    await pg.click('[data-action=pay-confirm]'); m = await barra(pg, 1800)
    R['p15_ya_pague_min'] = min(x[1] for x in m); R['p15_ya_pague_muestras'] = len(m)
    R['ok_p15_ya_pague_no_reinicia'] = len(m) > 20 and R['p15_ya_pague_min'] >= R['p15_reposo'] - 0.5 and abs(m[-1][1] - R['p15_reposo']) < 0.5
    R['errores_p15_ya_pague'] = errs; await ctx.close()
    # 2) cualquier cosa que redibuja Tu plata sin cambiar el ahorro: el tema, y un redibujado de la pantalla (lo que hace llegar un cambio de otro teléfono)
    ctx, pg, errs = await p15_abrir(nueva)
    R['p15_reposo2'] = (await barra(pg, 200))[-1][1]
    await pg.evaluate("S.theme='dark';save();applyTheme();render(true)"); m = await barra(pg, 1200)
    R['ok_p15_tema_no_reinicia'] = len(m) > 10 and min(x[1] for x in m) >= R['p15_reposo2'] - 0.5
    await pg.evaluate("render(true)"); m = await barra(pg, 1200)
    R['ok_p15_redibujar_no_reinicia'] = len(m) > 10 and min(x[1] for x in m) >= R['p15_reposo2'] - 0.5
    R['errores_p15_tema'] = errs; await ctx.close()
    # 3) cuando sí cambia lo ahorrado: «Agregué» ₡50,000 (12 % → 16 %): se mueve desde donde estaba, no desde 0
    ctx, pg, errs = await p15_abrir(nueva)
    R['p15_reposo3'] = (await barra(pg, 200))[-1][1]
    await pg.evaluate("shFund('add')"); await esperar(pg, 600)   # v7.82: «Agregué» quedó en Tu plata; la misma hoja, abierta con la barra de Progreso detrás
    await pg.fill('#fAmt', '50000'); await pg.evaluate("window.__bar.length=0"); await pg.click('[data-action=fund-save]'); m = await barra(pg, 1800)
    R['p15_agregue_min'] = min(x[1] for x in m); R['p15_agregue_final'] = m[-1][1]
    R['p15_agregue_intermedios'] = sum(1 for x in m if R['p15_reposo3'] + 0.3 < x[1] < m[-1][1] - 0.3)   # sube de a poco (la transición de siempre), no salta
    R['ok_p15_agregue_sube_desde_donde_estaba'] = len(m) > 20 and R['p15_agregue_min'] >= R['p15_reposo3'] - 0.5 and m[-1][1] > R['p15_reposo3'] + 2 and R['p15_agregue_intermedios'] >= 3
    R['errores_p15_agregue'] = errs; await ctx.close()
    # 4) control: llegar a Tu plata desde otra pestaña sigue animando desde 0 hasta su lugar
    ctx, pg, errs = await p15_abrir(nueva)
    await ir(pg, 'today'); await esperar(pg, 400); await pg.evaluate("window.__bar.length=0")
    await ir(pg, 'progress'); m = await barra(pg, 1800)
    R['p15_llegar_primer_cuadro'] = m[0][1] if m else None
    R['ok_control_p15_llegar_anima_desde_cero'] = len(m) > 20 and m[0][1] < 1 and abs(m[-1][1] - R['p15_reposo']) < 0.5
    R['errores_p15_llegar'] = errs; await ctx.close()
    return R


CASOS = [('p08', p08), ('p16', p16), ('p13', p13), ('p11', p11), ('p12', p12), ('p15', p15)]


async def todo(nueva):
    R = {}
    for nombre, fn in CASOS:
        if quiere(nombre):
            R.update(await fn(nueva))
    return R

if __name__ == '__main__':
    correr('v761test', todo)
