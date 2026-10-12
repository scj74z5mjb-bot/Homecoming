# Cierre del 12 oct (respuestas de Wilmer del 9 y 10 oct) sobre la maqueta O. Ediciones exactas: cada texto a reemplazar aparece una sola vez (o las veces dichas).
# Parte siempre de maq-O/index.sinwebp.O3.html (la maqueta O del 9 oct, md5 5dd3fea8…; sin la línea const WEBP=) y escribe maq-O/index.sinwebp.html,
# así se puede repetir. Revisión del 12 oct: px_day_close con las dos primeras frases de la captura de S1b; ct_mn1n_b también «por día». Después: guiones/armar_app.py (o el armar_app.py de la raíz de trabajo, que además comprueba el md5 843b34cf de la línea) pone la línea WEBP
# justo después de «const ART={». No imprime nunca la línea WEBP. Lee también maq-v757/index.sinwebp.html (la hoja «Ya pagué» de la v7.57 para W6). No abre ningún .xlsx.
import os, sys, hashlib
SP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
O = f'{SP}/maq-O'
base = open(f'{O}/index.sinwebp.O3.html', encoding='utf-8').read()
assert hashlib.md5(base.encode()).hexdigest().startswith('5dd3fea8'), 'la base no es la maqueta O del 9 oct'
s = base
assert not any(l.startswith('const WEBP=') for l in s.split('\n'))

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:90])
    s = s.replace(old, new)

# ---------------------------------------------------------------- textos nuevos (es y en): mismas claves y mismos {marcadores}
ES = '''px_to_set_aside:"Por apartar", px_day_eb:"Por día", px_day_sub:"del mes, parejo", px_day_sheet:"Lo que te queda en el mes, repartido parejo entre los días de un pago al siguiente.", px_day_days:"Entre {n} días, de un pago al siguiente", px_day_per:"{amount} por día", px_day_round:"Redondeado", px_day_close:"Es un reparto parejo, no lo que tenés hoy. Si un día gastás más, a los otros les toca menos.", '''
EN = '''px_to_set_aside:"To set aside", px_day_eb:"Per day", px_day_sub:"of the month, evenly", px_day_sheet:"What you have left this month, split evenly over the days from one payday to the next.", px_day_days:"Over {n} days, payday to payday", px_day_per:"{amount} a day", px_day_round:"Rounded", px_day_close:"This is an even split, not what you have today. If you spend more one day, the others get less.", '''
rep('px_yv_start:"Si empezás hoy de cero', ES + 'px_yv_start:"Si empezás hoy de cero')
rep('px_yv_start:"If you start from zero', EN + 'px_yv_start:"If you start from zero')

# ---------------------------------------------------------------- 1. O3c (LENGUAJE 33): el carrusel con los stickers del tamaño de antes (la grilla de 3 de v7.57 y N: (ancho − 2 × 12) ÷ 3) y el cuarto asomado
rep('.stk-tira figure{flex:0 0 calc((100% - 44px)/3);min-width:0;scroll-snap-align:start}',
    '.stk-tira figure{flex:0 0 calc((100% - 24px)/3);min-width:0;scroll-snap-align:start} /* O4 · O3c (Wilmer, 9 oct: «carrusel grande»): cada sticker mide lo mismo que en la grilla de 3 de v7.57 y N ((ancho − 2 × 12) ÷ 3); el cuarto asoma en el margen de la tarjeta */')

# ---------------------------------------------------------------- 2. O4c (LENGUAJE 33): la fila del ahorro de Tu plata, sin apartar, dice «Por apartar»
rep("t('px_o_fund'),fundDone?t('mn_o_fund_done'):t('px_to_pay')", "t('px_o_fund'),fundDone?t('mn_o_fund_done'):t('px_to_set_aside')")

# ---------------------------------------------------------------- 3. O6c (LENGUAJE 33): «Lo de más, a tus deudas» en la hoja «Cuánto pago al mes» (f_budget solo se usa ahí)
rep('f_budget:"Lo de más, al mes"', 'f_budget:"Lo de más, a tus deudas"')
rep('f_budget:"On top, a month"', 'f_budget:"Extra, toward your debts"')

# ---------------------------------------------------------------- 4. S1b (LENGUAJE 34): «Por semana» pasa a «Por día»: lo que te queda ÷ los días de un pago al siguiente (los de paydays(), nunca los que faltan),
#    hacia abajo a la centena (a la unidad en dólares). weekAmount y simulate no se tocan: la cuenta va aparte (dayAmount).
rep("function pxDuoO(free,wk,pd){const d=daysToPay();return `<div class=\"e1-duo px-duo\" id=\"mnDuo\">${wk>0?pxMiniO('wkMini','week',t('px_wk_eb'),t('px_wk_about',{amount:money(wk)}),'','',money(wk)):''}",
    "/* O4 · S1b (Wilmer, 10 oct: «1 por día»): lo que te queda ÷ los días de un pago al siguiente (los mismos de la cuenta de hoy, paydays().days), hacia abajo a la centena; en dólares, a la unidad. Si da 0 (menos de ₡100 por día) la cajita no sale, como antes «Por semana» con 0 */\n"
    "function dayAmount(){const free=freeCash(),pd=paydays(),st=(S.cur||'₡')==='₡'?100:1;return free>0?Math.floor(Math.floor(free/pd.days)/st)*st:0;}\n"
    "function pxDuoO(free,wk,pd){const d=daysToPay(),dy=dayAmount();return `<div class=\"e1-duo px-duo\" id=\"mnDuo\">${dy>0?pxMiniO('wkMini','week',t('px_day_eb'),t('px_wk_about',{amount:money(dy)}),t('px_day_sub'),'',money(dy)):''}")
rep("function shWeek(){const free=freeCash(),wk=weekAmount();openSheet(`<span class=\"card-art\">${art('wallet')}</span><h3>${t('px_wk_eb')}</h3><div class=\"e1-duo\">${kMini(t('mn_left_eb'),money(Math.max(0,free)),'')}${kMini(t('px_wk_eb'),t('px_wk_about',{amount:money(wk)}),'')}</div><p class=\"body\">${t('px_wk_sheet')}</p>`,{k:'week',f:shWeek});}",
    "function shWeek(){const free=freeCash(),pd=paydays(),dy=dayAmount(),pdia=free>0?Math.floor(free/pd.days):0,row=(a,b)=>`<div class=\"runway\"><span>${a}</span><strong>${b}</strong></div>`; /* O4 · S1b: la hoja de «Por día» con su cuenta (los textos de la opción S1b; «Redondeado» en vez de «Hacia abajo, a la centena», Wilmer 10 oct) */\n"
    "  openSheet(`<span class=\"card-art\">${art('wallet')}</span><h3>${t('px_day_eb')}</h3><div class=\"e1-duo\">${kMini(t('mn_left_eb'),money(Math.max(0,free)),'')}${kMini(t('px_day_eb'),t('px_wk_about',{amount:money(dy)}),'')}</div><p class=\"body\">${t('px_day_sheet')}</p><div class=\"px-calc\">${row(t('mn_left_eb'),money(free))}${row(t('px_day_days',{n:pd.days}),t('px_day_per',{amount:money(pdia)}))}${row(t('px_day_round'),t('px_wk_about',{amount:money(dy)}))}</div><p class=\"body\">${t('px_day_close')}</p>`,{k:'week',f:shWeek});}")
# el primer consejo del recorrido de Tu plata hablaba de «cuánto es por semana»: ahora la cajita dice por día (texto cambiado por S1b: lo aprueba Wilmer)
rep('ct_mn1_b:"Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por semana.', 'ct_mn1_b:"Es lo que te queda del mes para lo que no está en lo básico, y cuánto es por día.')
rep('ct_mn1_b:"It is what is left of the month for what is not in your essentials, and how much that is per week.', 'ct_mn1_b:"It is what is left of the month for what is not in your essentials, and how much that is per day.')
# el mismo consejo cuando falta lo básico (ct_mn1n_b) también decía «por semana» (revisión del 12 oct; texto cambiado por S1b: lo aprueba Wilmer)
rep('ct_mn1n_b:"Anotá lo básico y te decimos cuánto te queda del mes y por semana.', 'ct_mn1n_b:"Anotá lo básico y te decimos cuánto te queda del mes y por día.')
rep('ct_mn1n_b:"Add your essentials and we will tell you what is left of the month and per week.', 'ct_mn1n_b:"Add your essentials and we will tell you what is left of the month and per day.')

# ---------------------------------------------------------------- 5. W23 (Wilmer, 10 oct: «maqueta, la raya se va con la etiqueta»): el monto de «Tu plan» lleva la etiqueta «Esto pagás al mes» (forma D, como la v7.60) y nunca raya, fondo ni crecimiento
rep("function tourRs(){let v='';try{v=localStorage.getItem('homecoming.proto.resalte')||'';}catch(e){}v=String(v).trim().toUpperCase();return /^[A-E]$/.test(v)?v:'A';}",
    "function tourRs(){return 'D';} /* O4 · W23 (Wilmer, 10 oct) · siempre la etiqueta D (spec 6l J), como el arreglo de la app en docs/investigacion/2026-10-10/w23-raya-recorrido/: un valor guardado en 'homecoming.proto.resalte' (A, B, C o E: la raya de 3 px, el fondo, el crecimiento, los carretes) ya no se lee */")
rep("{sel:'#planHead',alt:'#planCard',t:'ct_debts1_t',b:'ct_debts1_b'}", "{sel:'#planHead',alt:'#planCard',mark:'.big',t:'ct_debts1_t',b:'ct_debts1_b'}", 2)
# la flecha de la etiqueta como en la v7.60 (8 px de base: con 6 quedaba una rendija, «está separado», Wilmer 8 oct)
rep(".tour-tag::before{content:'';position:absolute;left:16px;top:-6px;border:6px solid transparent;border-top:0;border-bottom-color:var(--cta)}",
    ".tour-tag::before{content:'';position:absolute;left:16px;top:-6px;border:6px solid transparent;border-top:0;border-bottom:8px solid var(--cta)} /* 8 oct · la base de la flecha entra 2 px en la burbuja redonda: con 6 px quedaba una rendija («está separado», Wilmer); la punta queda donde estaba */")
rep(".card .big.rs-D+.tour-tag::before{left:-6px;top:50%;margin-top:-6px;border:6px solid transparent;border-left:0;border-right-color:var(--cta)}",
    ".card .big.rs-D+.tour-tag::before{left:-6px;top:50%;margin-top:-6px;border:6px solid transparent;border-left:0;border-right:8px solid var(--cta)}")
rep(".card .big.rs-D+.tour-tag.tag-below::before{left:16px;top:-6px;margin-top:0;border:6px solid transparent;border-top:0;border-bottom-color:var(--cta)}",
    ".card .big.rs-D+.tour-tag.tag-below::before{left:16px;top:-6px;margin-top:0;border:6px solid transparent;border-top:0;border-bottom:8px solid var(--cta)}")

# ---------------------------------------------------------------- 6. Respuestas del 10 oct que tocan la maqueta
# W2 b · «Esta deuda ya está en cero.» en una línea: la columna de montos se iguala solo entre las deudas con saldo (una en cero no tiene barrita y su ₡0 ya no ocupa el ancho del monto más largo)
rep("function pxFitList(){document.querySelectorAll('#view .e3-deudas .lst').forEach(l=>{const a=[...l.querySelectorAll('.lamt')];a.forEach(x=>{x.style.minWidth='';});const w=Math.max(0,...a.map(x=>x.getBoundingClientRect().width));if(w>0)a.forEach(x=>{x.style.minWidth=w+'px';x.style.textAlign='right';});});}",
    "function pxFitList(){document.querySelectorAll('#view .e3-deudas .lst').forEach(l=>{const a=[...l.querySelectorAll('.lamt')];a.forEach(x=>{x.style.minWidth='';x.style.textAlign='';});const v=a.filter(x=>!x.closest('.lrow.done'));const w=Math.max(0,...v.map(x=>x.getBoundingClientRect().width));if(w>0)v.forEach(x=>{x.style.minWidth=w+'px';x.style.textAlign='right';});});} /* O4 · W2 b (Wilmer, 10 oct): una deuda en cero no toma el ancho del monto más largo, así «Esta deuda ya está en cero.» cabe en una línea */")
# W4 c · la frase de «Ya pagué» es la F3 («Lo que pagás por encima de los intereses baja tu deuda y trae horas a casa.»); pf-1…pf-4 en <body> siguen sirviendo para probar otra
rep("function ypF(){const c=document.body.classList;for(let n=1;n<=4;n++)if(c.contains('pf-'+n))return n;return 4;}",
    "function ypF(){const c=document.body.classList;for(let n=1;n<=4;n++)if(c.contains('pf-'+n))return n;return 3;} /* O4 · W4 c (Wilmer, 10 oct): sin clase, la F3 */")
# W6 a · la hoja «Ya pagué» de la v7.57 («como hoy») queda en la maqueta para comparar: con yp-hoy en <body> (lo pone el panel) shPay abre la de v7.57, copiada tal cual
L57 = open(f'{SP}/maq-v757/index.sinwebp.html', encoding='utf-8').read().split('\n')
i57 = [k for k, l in enumerate(L57) if l.startswith('function shPay(id,amount){')]
assert len(i57) == 1
j57 = next(k for k in range(i57[0], i57[0] + 12) if L57[k].endswith('upd();}'))
hoy = '\n'.join(L57[i57[0]:j57 + 1])
assert hoy.count('function shPay(id,amount){') == 1 and j57 - i57[0] == 6, (j57 - i57[0])
hoy = hoy.replace('function shPay(id,amount){', 'function shPayHoy(id,amount){', 1)
rep("function shPay(id,amount){const d=S.debts.find(x=>x.id===id);",
    "/* O4 · W6 a (Wilmer, 10 oct): la hoja «Ya pagué» de la v7.57, tal cual, para comparar desde el panel de la maqueta (body.yp-hoy); payConfirm es el mismo */\n" + hoy + "\n"
    "function shPay(id,amount){if(document.body.classList.contains('yp-hoy'))return shPayHoy(id,amount);const d=S.debts.find(x=>x.id===id);")
# W11 b · el ahorro con ₡0: al abrir la cajita, la frase de la app en vez de la lista vacía
rep("rows||`<p class=\"body\">${tm('fl_empty','px_fl_empty')}</p>`", "rows||`<p class=\"body\">${S.fund.balance>0?tm('fl_empty','px_fl_empty'):t('sav_hero_zero')}</p>` /* O4 · W11 b: con ₡0, «Todavía no tenés ahorro de emergencia…» */")
# W19 a · al terminar de activar el respaldo te deja en «Tu respaldo» (antes cerraba Ajustes y salía a Hoy)
rep("await syncIdle();if(SY!==sy)return;await syncNow();if(SY!==sy)return;if($('syConf'))closeSheet(true);toast(SY.ver?t('sy_done'):t('sy_st_err'));}",
    "await syncIdle();if(SY!==sy)return;await syncNow();if(SY!==sy)return;if($('syConf')){setKeep=true;try{closeSheet(true);}finally{setKeep=false;}} /* O4 · W19 a (Wilmer, 10 oct): la hoja se cierra y te quedás en «Tu respaldo» (o en Ajustes), viendo que quedó activo */toast(SY.ver?t('sy_done'):t('sy_st_err'));}")
# N58-5 b · «36%» sin espacio en español en el paso 4 (Tu plan ya lo decía así: plan_aval «({apr}% al año)»)
for k in ('wz4_why_aval', 'wz4_why_aval_tiny', 'wz4_why_aval_costs', 'px_wz4_why_aval', 'px_wz4_why_aval_tiny', 'px_wz4_why_aval_costs'):
    import re
    m = [x for x in re.finditer(r'(?:^|[^a-z_])' + k + r':"([^"]*)"', s) if '{apr}\u00a0%' in x.group(1) or '{apr} %' in x.group(1)]   # sin px_ el espacio es uno duro (U+00A0); con px_, uno normal
    assert len(m) == 1, (k, len(m))
    old = m[0].group(0)[1:]
    assert old.startswith(k + ':"') and s.count(old) == 1, (k, s.count(old))
    rep(old, old.replace('{apr}\u00a0%', '{apr}%').replace('{apr} %', '{apr}%'))

# ---------------------------------------------------------------- CSS (solo tokens que ya existen)
CSS = '''
/* O4 (12 oct) · respuestas de Wilmer del 9 y 10 oct. Solo tokens que ya existen: ningún color escrito a mano. */
.px-calc{margin:10px 0 4px}.px-calc .runway{gap:12px;padding:10px 0;border-top:1px solid var(--hair)}.px-calc .runway strong{white-space:nowrap;font-variant-numeric:tabular-nums} /* S1b · la cuenta de «Por día» */
.chip[data-action=currency]{min-width:44px;justify-content:center} /* W7 a · las monedas de Ajustes a 44 px */
#splitCard .wz-rows{background:none;border:0;border-radius:0;padding:0} /* W8 a · «Cuánto va a cada deuda este mes» sin la caja: la lista va directo sobre la tarjeta */
'''
rep("\n.bar.thick{height:18px}", "\n.bar.thick{height:18px}" + CSS)

assert '(?<' not in s
assert not any(l.startswith('const WEBP=') for l in s.split('\n'))
open(f'{O}/index.sinwebp.html', 'w', encoding='utf-8').write(s)
print('ok', len(base), '->', len(s), 'caracteres')
