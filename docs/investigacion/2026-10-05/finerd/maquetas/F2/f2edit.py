# F2 · «Sobres»: ediciones exactas sobre maq-F2/app/index.html (copia de maq-E1). Cada texto a reemplazar tiene que aparecer UNA sola vez; si no, para (regla 4).
# No imprime la línea const WEBP=. Uso: python3 f2edit.py
import sys, os
RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app', 'index.html')
s = open(RUTA, encoding='utf-8').read()

def una(old, new, nombre):
    global s
    n = s.count(old)
    if n != 1:
        print('PARA: «%s» aparece %d veces (tiene que ser 1)' % (nombre, n)); sys.exit(1)
    s = s.replace(old, new)
    print('ok:', nombre)

# ---------------------------------------------------------------- CSS
CSS = r'''/* ===== F2 · «Sobres» (maqueta, no es la app). Base: E1. Solo tokens que ya existen; :root no cambia ===== */
/* --- F2-HOY:inicio · cabecera de horas, tarjeta del pago más compacta --- */
.f2-hours{margin:0 0 10px}
.f2-hours .eyebrow{margin:0}
.f2-hours .num{font-weight:700;font-family:var(--ui);font-size:2.75rem;line-height:1.1;letter-spacing:-.045em;font-variant-numeric:tabular-nums;white-space:nowrap;margin:2px 0 0;color:var(--text)}
.f2-hours .sub{font-size:var(--t-lectura);line-height:1.4;color:var(--muted);margin:2px 0 0}
.focus-card.f2-pay{padding:18px 20px 8px;margin:0 0 12px}
.f2-pay .card-art{width:76px;height:57px;margin:-6px -6px 0 10px}
.f2-pay .card-art+.eyebrow{min-height:44px}
.focus-card.f2-pay .big{font-size:min(2.5rem,calc(100cqi/(var(--n,8)*.68)));margin:2px 0 2px}
.f2-pay .btn.wide{margin-top:10px}
.f2-pay .door{margin-top:6px}
.e1-duo>.card{padding:14px 16px}.e1-duo .mini .door{margin-top:6px;padding-top:6px} /* cajitas de E1 con 16 px de aire (en E1, 20) para que quepan en 390 × 844 */
@media (max-height:600px){.f2-pay .card-art{display:none}.f2-pay .card-art+.eyebrow{min-height:0}} /* 320 × 568: sin la ventanita, «Ya pagué» queda arriba de las pestañas */
/* --- F2-HOY:fin --- */
/* --- F2-TOTAL:inicio · «Debés en total» como cabecera de 44 px, sin tarjeta --- */
.f2-tot{margin:0 0 16px}
.f2-tot .eyebrow{margin:0}
.f2-tot .num{font-weight:700;font-family:var(--ui);font-size:min(2.75rem,calc((100vw - 40px)/(var(--n,8)*.66)));line-height:1.1;letter-spacing:-.045em;font-variant-numeric:tabular-nums;white-space:nowrap;margin:2px 0 0;color:var(--text)}
.f2-totrow{display:flex;flex-wrap:wrap;align-items:center;column-gap:12px}
.f2-totrow .sub{font-size:var(--t-lectura);line-height:1.4;color:var(--muted);margin:0}
.f2-totrow .door{width:auto;flex:none;margin:0 0 0 auto;padding:6px 0;gap:6px}
@media (max-width:359px){.f2-totrow .sub{display:none}} /* a 320 «En 3 deudas.» no cabe junto a «Ver deuda por deuda»; el «1 de 3» de abajo ya cuenta las deudas */
/* --- F2-TOTAL:fin --- */
/* --- F2-SOBRE:inicio · el sobre de una deuda y el carrusel (la maqueta F3 los reusa tal cual: CSS + f2Sobre()) --- */
.f2-deudas{margin:0 0 20px}
.f2-car{display:flex;gap:12px;overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;margin:0 -20px;padding:2px 20px 6px;scroll-padding:0 20px}
.f2-car::-webkit-scrollbar{display:none}
.f2-car:focus-visible{outline:2px solid var(--cta);outline-offset:-2px;border-radius:20px}
.f2-sobre{position:relative;overflow:hidden;flex:0 0 calc(82% + 32.8px);min-width:0;scroll-snap-align:start;display:flex;flex-direction:column;background:var(--card);border-radius:20px;box-shadow:inset 0 0 0 1px var(--hair);padding:22px 18px 16px;container-type:inline-size}
.f2-car.one .f2-sobre{flex-basis:100%}
.f2-sobre:before{content:"";position:absolute;left:0;right:0;top:0;height:6px;background:var(--rc,var(--line))}
.f2-top{display:block;width:100%;color:var(--text);-webkit-tap-highlight-color:transparent}
.f2-n{display:block;font:650 var(--t-lectura)/1.35 var(--ui);overflow-wrap:anywhere}
.f2-amt{display:block;font-weight:700;font-family:var(--ui);font-size:min(2.5rem,calc(100cqi/(var(--n,8)*.66)));line-height:1.15;letter-spacing:-.045em;font-variant-numeric:tabular-nums;white-space:nowrap;margin:4px 0 2px}
.f2-sub{display:block;font-size:var(--t-rotulo);line-height:1.4;color:var(--muted)}
.f2-bar{display:block;height:4px;border-radius:99px;background:var(--hair);overflow:hidden;margin:12px 0 14px}
.f2-bar i{display:block;height:100%;background:var(--rc,var(--cta));border-radius:99px}
.f2-sobre .btn{margin-top:auto}
.f2-top+.btn,.f2-top+.f2-done{margin-top:auto}
.f2-done{display:flex;align-items:center;justify-content:center;gap:6px;min-height:50px;font-weight:650;color:var(--green);margin-top:auto}
.f2-pos{display:flex;align-items:center;justify-content:center;gap:10px;margin:6px 0 2px;min-height:20px}
.f2-dots{display:flex;gap:6px}.f2-dots i{width:7px;height:7px;border-radius:50%;background:var(--line)}.f2-dots i.on{background:var(--cta)}
.f2-count{font-size:var(--t-rotulo);line-height:1.4;color:var(--muted);font-variant-numeric:tabular-nums}
.f2-deudas .f2-tog{margin-top:4px}
@media (prefers-reduced-motion:reduce){.f2-car{scroll-behavior:auto}}
@media (max-height:600px){.f2-sobre{padding:18px 18px 12px}.f2-bar{margin:8px 0 10px}.f2-sobre .btn{min-height:44px;padding:10px 16px}.f2-done{min-height:44px}} /* 320 × 568: el sobre más bajo */
/* --- F2-SOBRE:fin --- */
/* --- F2-LISTA:inicio · «Ver todas en lista»: la lista de E2 (círculo con icono, nombre, bajada, saldo, flecha, barra fina) --- */
.f2-lst{border-top:1px solid var(--hair);margin:0 0 4px}
.f2-lrow{display:flex;align-items:center;gap:12px;width:100%;min-height:64px;padding:10px 0;border-bottom:1px solid var(--hair);color:var(--text);text-align:left;-webkit-tap-highlight-color:transparent}
.f2-lico{flex:none;width:40px;height:40px;border-radius:50%;background:var(--accent-soft);color:var(--accent);display:grid;place-items:center}
.f2-lico svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.f2-lico svg .sym{fill:currentColor;stroke:none;font:700 8px/1 var(--ui)}
.f2-lt{flex:1;min-width:0;display:block}
.f2-ltt{display:block;font-size:var(--t-lectura);line-height:1.3;font-weight:600;overflow-wrap:anywhere}
.f2-lt small{display:block;font-size:var(--t-rotulo);line-height:1.35;color:var(--muted);margin-top:2px;font-weight:400}
.f2-lamt{flex:none;font-size:var(--t-lectura);font-weight:650;font-variant-numeric:tabular-nums;white-space:nowrap}
.f2-lrow .chev{flex:none;font-size:1.375rem;line-height:1;color:var(--muted);margin-left:-4px}
.f2-lst .f2-bar{height:2px;margin:8px 0 0}.f2-lst .f2-bar i{background:var(--cta)}
.f2-lrow.done .f2-ltt,.f2-lrow.done .f2-lamt{color:var(--muted)}
/* --- F2-LISTA:fin --- */
#view.view-in>.f2-hours,#view.view-in>.f2-tot,#view.view-in>.f2-deudas{animation:e1in .16s ease-out both}
@media (prefers-reduced-motion:reduce){#view.view-in>.f2-hours,#view.view-in>.f2-tot,#view.view-in>.f2-deudas{animation:none!important}}
</style>
</head>'''
una('</style>\n</head>', CSS, 'CSS de F2')

# ---------------------------------------------------------------- I18N (regla 7: es y en)
una('  debts_hero:"En {count} deudas.",',
    '  debts_hero:"En {count} deudas.",\n  f2_falta:"Te faltan", f2_salir:"horas de trabajo para salir", f2_due_mo:"toca pagar el {day} · {amount} al mes", f2_list:"Ver todas en lista", f2_one:"Ver de a una", until_to:"hasta el {payday}",',
    'I18N.es')
una('debts_hero:"Across {count} debts.",',
    'debts_hero:"Across {count} debts.",\n  f2_falta:"You have", f2_salir:"hours of work to get out of debt", f2_due_mo:"due on the {day} · {amount} a month", f2_list:"See all as a list", f2_one:"See one at a time", until_to:"until the {payday}",',
    'I18N.en')

# ---------------------------------------------------------------- JS: el sobre, la lista y el carrusel
JS = r'''/* ===== F2-SOBRE:inicio · el sobre de una deuda (el CSS está en el bloque F2-SOBRE del <style>; la maqueta F3 lo reusa) ===== */
let f2List=false; /* F2 · «Ver todas en lista»: false = sobres, true = lista; solo en memoria (recargar vuelve a los sobres) */
const f2Rank=()=>S.debts.filter(d=>d.balance>.005).sort((a,b)=>b.balance-a.balance); /* el mismo orden del anillo de «Debés en total» (shTotal) */
function f2Color(d,rk){const i=rk.indexOf(d);return i>=0&&(i<5||rk.length<=6)?'var(--ring-'+(i+1)+')':'var(--line)';} /* el color de su pedazo del anillo; con más de 6, las pequeñas son gris como «Otras» */
function f2Pct(d){const p=S.payments.filter(x=>x.debt===d.id).reduce((a,x)=>a+principalOf(x),0),tt=p+Math.max(0,d.balance);return tt>0?Math.max(0,Math.min(100,p/tt*100)):0;} /* capital pagado ÷ (capital pagado + saldo); solo lee */
function f2Sub(d,x){const live=d.balance>.005;return !live?t(d.type==='cuotas'?'cuo_done':'dh_zero'):x&&x.paid?t('paid_on',{day:ordDay(new Date(x.paid.date+'T12:00').getDate())}):d.type==='cuotas'?`${t('cuo_row',{cuota:money(d.min),n:cuoLeft(d)})} · ${t('due_day',{day:ordDay(dueThisMonth(d))})}`:t('f2_due_mo',{day:ordDay(dueThisMonth(d)),amount:money(x?x.amount:dueMin(d))});}
/* x = el pago de este mes de esa deuda (monthPayments); d = la deuda; rk = f2Rank() */
function f2Sobre(d,rk,x){const live=d.balance>.005,m=money(d.balance);
  const act=live&&x?(x.paid?`<div class="f2-done"><span aria-hidden="true">✓</span> ${t('paid_done')}</div>`:`<button class="btn wide" data-action="pay" data-id="${esc(d.id)}" data-amount="${Math.round(x.amount)}">${t('paid_btn')}</button>`):'';
  return `<article class="f2-sobre" style="--rc:${f2Color(d,rk)}"><button class="f2-top" data-action="dhist" data-id="${esc(d.id)}"><span class="f2-n">${esc(d.name)}</span><span class="f2-amt"${bigN(m)}>${m}</span><span class="f2-sub">${f2Sub(d,x)}</span><span class="f2-bar" aria-hidden="true"><i style="width:${f2Pct(d).toFixed(1)}%"></i></span></button>${act}</article>`;}
/* el carrusel entero: los sobres, los puntitos con «1 de 3», la fila para cambiar a lista y «Agregar una deuda» */
function f2Deudas(){const rk=f2Rank(),mp=monthPayments(),ord=S.debts.filter(d=>d.type!=='cuotas').concat(S.debts.filter(d=>d.type==='cuotas')),n=ord.length,add=`<button class="add" data-action="edit" data-id="">+ ${t('add_debt')}</button>`;
  if(!n)return add;
  const body=f2List?`<div class="f2-lst">${ord.map(d=>f2Lrow(d,rk,mp.find(y=>y.d===d))).join('')}</div>`
    :`<div class="f2-car${n>1?'':' one'}" id="f2Car" role="region" tabindex="0" aria-label="${t('your_debts')}">${ord.map(d=>f2Sobre(d,rk,mp.find(y=>y.d===d))).join('')}</div>${n>1?`<div class="f2-pos"><span class="f2-dots" id="f2Dots" aria-hidden="true">${ord.map((d,i)=>`<i${i?'':' class="on"'}></i>`).join('')}</span><span class="f2-count" id="f2Count" aria-live="polite">${t('tour_count',{n:1,total:n})}</span></div>`:''}`;
  return `<section class="f2-deudas" aria-label="${t('your_debts')}">${body}${n>1?door('f2list',t(f2List?'f2_one':'f2_list'),'f2-tog',' id="f2Tog"'):''}${add}</section>`;}
/* los puntitos y el «1 de 3» siguen al carrusel (un solo oyente de scroll, pasivo, en captura porque scroll no sube) */
(function(){const upd=c=>{const f=c.firstElementChild;if(!f)return;const n=c.children.length,w=f.getBoundingClientRect().width+12,mx=c.scrollWidth-c.clientWidth,i=c.scrollLeft>=mx-2?n-1:Math.min(n-1,Math.round(c.scrollLeft/w));
  document.querySelectorAll('#f2Dots i').forEach((d,k)=>d.classList.toggle('on',k===i));const ct=document.getElementById('f2Count');if(ct)ct.textContent=t('tour_count',{n:i+1,total:n});};
  document.addEventListener('scroll',e=>{const g=e.target;if(g&&g.id==='f2Car')upd(g);},{capture:true,passive:true});})();
/* ===== F2-SOBRE:fin ===== */
/* ===== F2-LISTA:inicio · la fila de la lista (E2): círculo con icono, nombre, bajada, saldo, flecha y barra fina ===== */
const F2ICO={card:'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4"/>',home:'<path d="M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',bag:()=>`<path d="M9.5 3h5l-2 3.5h-1z"/><path d="M11.5 6.5h1c3.8 3.4 6 6.5 6 9.4A4.8 4.8 0 0 1 13.7 21h-3.4A4.8 4.8 0 0 1 5.5 15.9c0-2.9 2.2-6 6-9.4z"/><text class="sym" x="12" y="17.6" text-anchor="middle">${esc(curSym())}</text>`}; /* los mismos trazos de la barra de pestañas */
function f2Lrow(d,rk,x){const live=d.balance>.005,k=d.type==='cuotas'?'bag':debtType(d)==='card'?'card':'home',ic=typeof F2ICO[k]==='function'?F2ICO[k]():F2ICO[k];
  return `<button class="f2-lrow${live?'':' done'}" data-action="dhist" data-id="${esc(d.id)}"><span class="f2-lico" aria-hidden="true"><svg viewBox="0 0 24 24">${ic}</svg></span><span class="f2-lt"><span class="f2-ltt">${esc(d.name)}</span><small>${f2Sub(d,x)}</small>${live?`<span class="f2-bar" aria-hidden="true"><i style="width:${f2Pct(d).toFixed(1)}%"></i></span>`:''}</span><span class="f2-lamt">${money(d.balance)}</span><span class="chev" aria-hidden="true">›</span></button>`;}
/* ===== F2-LISTA:fin ===== */
'''
una('/* v7.52 · bolsa de plata (spec 6l, F6)', JS + '/* v7.52 · bolsa de plata (spec 6l, F6)', 'JS de F2 (sobre, carrusel, lista)')

# ---------------------------------------------------------------- el clic de «Ver todas en lista» / «Ver de a una»
una("    case 'dhist':shHist(id,b.dataset.p);break;",
    "    case 'f2list':f2List=!f2List;render(true);{const g=document.getElementById('f2Tog');if(g)g.focus({preventScroll:true});}break; /* F2 · sobres ⇄ lista */\n    case 'dhist':shHist(id,b.dataset.p);break;",
    'clic f2list')

# ---------------------------------------------------------------- Hoy
una('  const ce=cuoEnding(),cuo=ce.length?',
    '  /* F2 · cabecera: las horas que faltan, grande y sin arte (spec 6l D2-A); conserva el id hoursCard y el carrete */\n  const f2hours=`<section class="f2-hours" id="hoursCard"><div class="eyebrow">${t(\'f2_falta\')}</div><div class="num"><span data-roll="${Math.round(th)}">${hrs(th)}</span></div><p class="sub">${t(\'f2_salir\')}</p></section>`;\n  const ce=cuoEnding(),cuo=ce.length?',
    'Hoy: cabecera de horas')
una('const focus=next?`<div class="focus-card"><span class="card-art">',
    'const focus=next?`<div class="focus-card f2-pay"><span class="card-art">', 'Hoy: tarjeta del pago (clase)')
una(":`<div class=\"focus-card\"><span class=\"card-art\">${art('sunrise')}</span><div class=\"eyebrow\">${t('eb_next')}</div><div class=\"focus-title\">",
    ":`<div class=\"focus-card f2-pay\"><span class=\"card-art\">${art('sunrise')}</span><div class=\"eyebrow\">${t('eb_next')}</div><div class=\"focus-title\">", 'Hoy: tarjeta «todo pagado» (clase)')
una('  ${nameCard}${focus}', '  ${nameCard}${f2hours}${focus}', 'Hoy: orden')
una('<section class="card mini" id="hoursCard"><div class="eyebrow">${t(\'eb_hours\')}</div><p class="num"><span data-roll="${Math.round(th)}">${hrs(th)}</span> h</p><p class="sub"></p>${td+cuoT>.005?door(\'total\',t(\'hours_open\')):\'\'}</section>',
    '<section class="card mini" id="homeCard"><div class="eyebrow">${t(\'hours_home_l\')}</div><p class="num"><span data-roll="${Math.round(h)}">${hrs(h)}</span> h</p><p class="sub"></p>${door(\'tab\',t(\'tab_progress\'),\'\',\' data-tab="progress"\')}</section>',
    'Hoy: cajita «Horas a casa»')

una("<p class=\"sub\">${t('r_left',{payday:ordDay(paydays().next.getDate())})}</p>", "<p class=\"sub\">${t('until_to',{payday:ordDay(paydays().next.getDate())})}</p>", 'Hoy: «hasta el 24» en una línea')
# la fila «¿Te cayó plata extra?» baja debajo de las dos cajitas (así las cajitas quedan antes del borde de abajo en 390 × 844)
EXTRA = "  ${live?`<div class=\"e1-row\" id=\"extraCard\">${door('extra',t('extra_door'))}</div>`:''}${cuo}\n"
una(EXTRA, '', 'Hoy: sale la fila de plata extra de arriba de las cajitas')
una("</section></div>\n  ${stepsHTML()}", "</section></div>\n" + EXTRA + "  ${stepsHTML()}", 'Hoy: la fila de plata extra va después de las cajitas')

# ---------------------------------------------------------------- Deudas
una("  return `<h1>${t('tab_debts')}</h1><p class=\"lead\">${t('debts_lead')}</p>${door('tour',t('ct_help'),'how',' data-tt=\"debts\"')}",
    "  return `<h1>${t('tab_debts')}</h1><p class=\"lead\">${t('debts_lead')}</p>", 'Deudas: «¿Cómo funciona…?» baja al final')
OLD_TOT = '''  <section class="card" id="totalCard"><span class="card-art">${art('hourglass')}</span><div class="eyebrow">${t('eb_total')}</div><div class="big"${bigN(money(total))}>${money(total)}</div>${S.debts.length>1?`<p class="money">${t('debts_hero',{count:S.debts.length})}</p>`:''}${total>.005?door('total',t('tot_open')):''}</section>'''
NEW_TOT = '''  <section class="f2-tot" id="totalCard"><div class="eyebrow">${t('eb_total')}</div><div class="num"${bigN(money(total))}>${money(total)}</div><div class="f2-totrow">${S.debts.length>1?`<p class="sub">${t('debts_hero',{count:S.debts.length})}</p>`:''}${total>.005?door('total',t('tot_open')):''}</div></section>
  ${f2Deudas()}'''
una(OLD_TOT, NEW_TOT, 'Deudas: «Debés en total» a 44 px + los sobres')
# la tarjeta «Tus deudas» de abajo (filas) sale: sus filas ahora son los sobres o la lista; la puerta del recorrido queda al final
a = s.index('''  <section class="card"><span class="card-art">${art('cards')}</span><h2>${t('your_debts')}</h2>''')
b_old = '''    <button class="add" data-action="edit" data-id="">+ ${t('add_debt')}</button></section>`;\n}'''
assert s.count('''  <section class="card"><span class="card-art">${art('cards')}</span><h2>${t('your_debts')}</h2>''') == 1
assert s.count(b_old) == 1
b = s.index(b_old) + len(b_old)
assert a < b and b - a < 3500, (a, b)
s = s[:a] + '''  ${door('tour',t('ct_help'),'how e1-end',' data-tt="debts"')}`;\n}''' + s[b:]
print('ok: Deudas: sale la tarjeta «Tus deudas» de abajo')

open(RUTA, 'w', encoding='utf-8').write(s)
print('listo')
